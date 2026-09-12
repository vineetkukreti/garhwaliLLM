#!/usr/bin/env python3
"""Push local MongoDB databases and collections to a remote MongoDB Atlas instance (e.g. Free Tier M0 512MB).

Usage:
  .venv/bin/python database/push_to_atlas.py
  .venv/bin/python database/push_to_atlas.py --production-only
  .venv/bin/python database/push_to_atlas.py --target-uri "<CUSTOM_URI>"
"""

import argparse
import os
import shutil
import subprocess
import sys
import time
from typing import List, Optional
import pymongo
from pymongo.errors import PyMongoError

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


ACTIVE_DBS = [
    "garhwali_mt_platform",
    "garhwali_mt_v4_1",
    "garhwali_mt_linguistics",
    "garhwali_mt_benchmarks",
    "garhwali_mt_catalog",
]

ALL_DBS = [
    "garhwali_mt_platform",
    "garhwali_mt_v4_1",
    "garhwali_mt_linguistics",
    "garhwali_mt_benchmarks",
    "garhwali_mt_catalog",
    "garhwali_mt_v4",
    "garhwali_mt_v3",
    "garhwali_mt_v2",
    "garhwali_mt_v1",
]


def print_banner(title: str) -> None:
    print("\n" + "=" * 64)
    print(f"  {title}")
    print("=" * 64)


def calculate_source_stats(source_client: pymongo.MongoClient, db_list: List[str]):
    print_banner("1. LOCAL MONGODB SOURCE STORAGE AUDIT")
    total_docs = 0
    total_storage = 0
    total_data = 0
    total_index = 0

    for db_name in db_list:
        db = source_client[db_name]
        try:
            stats = db.command("dbStats")
        except Exception:
            continue
        docs = stats.get("objects", 0)
        data_mb = stats.get("dataSize", 0) / (1024 * 1024)
        storage_mb = stats.get("storageSize", 0) / (1024 * 1024)
        index_mb = stats.get("indexSize", 0) / (1024 * 1024)
        total_mb = (stats.get("storageSize", 0) + stats.get("indexSize", 0)) / (1024 * 1024)

        print(f"📦 {db_name:26}: {docs:6,} docs | Storage: {storage_mb:5.2f} MB | Index: {index_mb:4.2f} MB | Total: {total_mb:5.2f} MB")

        total_docs += docs
        total_data += stats.get("dataSize", 0)
        total_storage += stats.get("storageSize", 0)
        total_index += stats.get("indexSize", 0)

    disk_footprint = (total_storage + total_index) / (1024 * 1024)
    print("-" * 64)
    print(f"Total Selected Documents:   {total_docs:,}")
    print(f"Total Storage on Disk:      {disk_footprint:.2f} MB (WiredTiger compressed)")
    print(f"Atlas Free Tier Limit:      512.00 MB")
    print(f"Capacity Utilized:          {(disk_footprint / 512.0) * 100:.1f}%")
    print(f"Free Margin on Atlas:       {512.0 - disk_footprint:.2f} MB ({(1 - disk_footprint / 512.0) * 100:.1f}% free)")
    print("-" * 64)
    return total_docs, disk_footprint


def push_with_native_tools(source_uri: str, target_uri: str, db_name: str) -> bool:
    """Stream dump and restore directly over gzip pipe."""
    dump_cmd = f'mongodump --uri="{source_uri}" --db="{db_name}" --archive --gzip'
    restore_cmd = f'mongorestore --uri="{target_uri}" --archive --gzip --drop --nsInclude="{db_name}.*"'
    pipe_cmd = f"{dump_cmd} | {restore_cmd}"

    res = subprocess.run(pipe_cmd, shell=True, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"\n    ❌ mongorestore failed for {db_name}: {res.stderr[-300:]}")
        return False
    return True


def push_with_pymongo(source_client: pymongo.MongoClient, target_client: pymongo.MongoClient, db_name: str, batch_size: int = 1000) -> None:
    """Fallback pure-python migration."""
    src_db = source_client[db_name]
    tgt_db = target_client[db_name]
    for coll_name in src_db.list_collection_names():
        if coll_name.startswith("system."):
            continue
        src_col = src_db[coll_name]
        tgt_col = tgt_db[coll_name]
        tgt_col.drop()

        cursor = src_col.find({}, batch_size=batch_size)
        batch = []
        for doc in cursor:
            batch.append(doc)
            if len(batch) >= batch_size:
                tgt_col.insert_many(batch, ordered=False)
                batch = []
        if batch:
            tgt_col.insert_many(batch, ordered=False)

        # Copy indexes
        try:
            for idx_name, idx_spec in src_col.index_information().items():
                if idx_name == "_id_":
                    continue
                tgt_col.create_index(
                    idx_spec["key"],
                    name=idx_name,
                    unique=idx_spec.get("unique", False),
                    sparse=idx_spec.get("sparse", False),
                )
        except Exception:
            pass


def push_all_databases(
    source_uri: str,
    target_uri: str,
    source_client: pymongo.MongoClient,
    target_client: pymongo.MongoClient,
    db_list: List[str],
):
    print_banner("2. PUSHING DATABASES TO MONGODB ATLAS")
    has_native = shutil.which("mongodump") and shutil.which("mongorestore")
    method = "Native High-Speed Pipeline (mongodump | mongorestore)" if has_native else "PyMongo Batch Ingestion"
    print(f"Migration Engine: {method}\n")

    start_time = time.time()

    for idx, db_name in enumerate(db_list, start=1):
        src_db = source_client[db_name]
        doc_count = sum(src_db[c].count_documents({}) for c in src_db.list_collection_names() if not c.startswith("system."))
        coll_count = len([c for c in src_db.list_collection_names() if not c.startswith("system.")])

        print(f"[{idx}/{len(db_list)}] 🚀 Migrating {db_name:26} ({coll_count:2} collections, {doc_count:6,} docs)...", end="", flush=True)

        db_start = time.time()
        success = False
        if has_native:
            success = push_with_native_tools(source_uri, target_uri, db_name)

        if not success:
            push_with_pymongo(source_client, target_client, db_name)

        db_elapsed = time.time() - db_start
        print(f" Done ({db_elapsed:.1f}s)")

    total_time = time.time() - start_time
    print_banner("3. VERIFICATION & DOCUMENT COUNT AUDIT")
    print(f"Migration completed in {total_time:.1f} seconds.\n")

    mismatches = 0
    total_verified_docs = 0

    for db_name in db_list:
        src_db = source_client[db_name]
        tgt_db = target_client[db_name]
        colls = [c for c in src_db.list_collection_names() if not c.startswith("system.")]
        print(f"📂 {db_name}:")
        for coll_name in colls:
            s_count = src_db[coll_name].count_documents({})
            t_count = tgt_db[coll_name].count_documents({})
            if s_count == t_count:
                print(f"   ✓ {coll_name:32}: {t_count:6,} == {s_count:6,} docs [MATCH]")
                total_verified_docs += t_count
            else:
                print(f"   ❌ {coll_name:32}: Target {t_count} != Source {s_count} [MISMATCH]")
                mismatches += 1

    print("\n" + "-" * 64)
    if mismatches == 0:
        print(f"🎉 SUCCESS: All {total_verified_docs:,} documents across {len(db_list)} databases")
        print(f"   and {sum(len(source_client[d].list_collection_names()) for d in db_list)} collections matched 100% on MongoDB Atlas!")
    else:
        print(f"⚠️ Warning: {mismatches} collection count mismatches detected.")
    print("-" * 64)


def main():
    parser = argparse.ArgumentParser(description="Push local MongoDB databases to remote MongoDB Atlas")
    parser.add_argument(
        "--target-uri",
        type=str,
        default=(
            os.environ.get("MONGODB_ATLAS_URI")
            or os.environ.get("TARGET_MONGO_URI")
            or (os.environ.get("MONGO_URI") if "mongodb.net" in (os.environ.get("MONGO_URI") or "") else None)
        ),
        help="Target remote MongoDB URI",
    )
    parser.add_argument(
        "--source-uri",
        type=str,
        default="mongodb://localhost:27017",
        help="Source local MongoDB URI (default: mongodb://localhost:27017)",
    )
    parser.add_argument(
        "--production-only",
        action="store_true",
        help="Sync only active production databases (v4_1, linguistics, benchmarks, platform, catalog: ~20.8MB)",
    )

    args = parser.parse_args()
    db_list = ACTIVE_DBS if args.production_only else ALL_DBS

    # Connect to local source
    try:
        source_client = pymongo.MongoClient(args.source_uri, serverSelectionTimeoutMS=3000)
        source_client.admin.command("ping")
    except Exception as e:
        print(f"Error connecting to local source MongoDB at {args.source_uri}: {e}")
        sys.exit(1)

    # Display audit
    calculate_source_stats(source_client, db_list)

    if not args.target_uri:
        print("\n❌ Error: Target MongoDB Atlas URI not found in .env (MONGO_URI) or arguments.")
        sys.exit(1)

    # Mask credentials for display
    masked_uri = args.target_uri
    if "@" in masked_uri:
        parts = masked_uri.split("@")
        masked_uri = parts[0][:15] + "...@" + parts[1]

    print(f"\nConnecting to remote MongoDB Atlas ({masked_uri})...")
    try:
        target_client = pymongo.MongoClient(args.target_uri, serverSelectionTimeoutMS=10000)
        target_client.admin.command("ping")
        print("✓ Successfully connected and authenticated to MongoDB Atlas!")
    except Exception as e:
        print(f"❌ Failed to connect to remote MongoDB Atlas: {e}")
        sys.exit(1)

    push_all_databases(
        source_uri=args.source_uri,
        target_uri=args.target_uri,
        source_client=source_client,
        target_client=target_client,
        db_list=db_list,
    )


if __name__ == "__main__":
    main()
