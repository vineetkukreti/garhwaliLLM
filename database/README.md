# Local MongoDB architecture

The local MongoDB instance is a **queryable mirror**, not the source of truth.
The versioned files and their hashes remain authoritative. Imports are
repeatable and every imported document records its release and source file.

## Database boundaries

| Database | Purpose | Main collections |
|---|---|---|
| `garhwali_mt_v1` | V1 experimental corpus only | `sentence_pairs`, `release_metadata` |
| `garhwali_mt_v2` | V2 defensible-SILVER corpus only | `sentence_pairs`, `release_metadata` |
| `garhwali_mt_v3` | V3 candidate/SILVER corpus only | `sentence_pairs`, `release_metadata` |
| `garhwali_mt_v4` | V4 research candidate only | `sentence_pairs`, `release_metadata` |
| `garhwali_mt_v4_1` | Files currently stored under `data/curated/gold` | `sentence_pairs`, `release_metadata` |
| `garhwali_mt_linguistics` | Reusable linguistic knowledge, never corpus rows | `grammar_rules`, `morphology`, `templates`, `lexicon`, `dialect_variants`, `lexical_relations`, `matrices`, `reference_pairs` |
| `garhwali_mt_catalog` | Cross-database discovery and import audit | `dataset_releases`, `source_registry`, `import_runs` |

Using one physical database per release makes accidental cross-version training
much harder than a single mixed `sentence_pairs` collection. Application code
must select an explicit database name; there is no unversioned corpus database.

V4.1 is kept separate from V4. Its current on-disk labels are preserved, but an
import does not certify the claimed reviewer identity, native-speaker review, or
Gold status. MongoDB is storage, not adjudication.

Raw scans, model files, DOCX files, and archives stay on disk/object storage.
MongoDB should store their manifest, checksum, licence, and URI—not duplicate
large binary blobs. Benchmarks are deliberately not imported by the default
command, preventing evaluation data from entering a training query.

## Document contract

Every corpus document receives a `_dataset` envelope:

```json
{
  "_id": "v2:GH-DEF-00043-gbm-hi",
  "_dataset": {
    "release_id": "v2",
    "quality_tier": "silver",
    "source_file": "data/curated/v2/splits/train.jsonl",
    "source_sha256": "...",
    "imported_at": "..."
  },
  "pair_id": "GH-DEF-00043-gbm-hi",
  "split": "train"
}
```

The importer fills a missing `split` from the canonical filename, rejects a row
whose embedded `split` disagrees with its file, and
rejects duplicate stable IDs across train/validation/test. It builds a staging
collection first and swaps it into place only after validation and indexing.

## Commands

```bash
# Service installed for this user
systemctl --user status garhwali-mongodb
mongosh mongodb://127.0.0.1:27117/admin --eval 'db.runCommand({ping: 1})'

# Preview inputs and validation without changing MongoDB
python database/import_local.py --dry-run

# Synchronize the canonical V1-V4.1 corpora, resources, and catalog
python database/import_local.py --apply

# Verify database counts and isolation
python database/import_local.py --verify
```

The service listens only on `127.0.0.1:27117` (27017 and 27018 were already
owned by an unrelated Docker stack). Authentication is currently disabled
because this is a local-only development instance. Do not expose port 27017.
Before any remote or multi-user use, enable authorization, create least-privilege
users, and use TLS.
