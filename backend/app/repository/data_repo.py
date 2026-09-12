"""MongoDB repository for accessing corpora, linguistics, benchmarks, and catalog."""

from __future__ import annotations
import math
from typing import Any, Optional, Dict, List
from pymongo import MongoClient, ASCENDING, DESCENDING
from ..config import settings


def paginate_query(
    collection,
    query: Dict[str, Any],
    projection: Optional[Dict[str, Any]] = None,
    sort: Optional[Any] = None,
    page: int = 1,
    page_size: int = 25,
    skip: Optional[int] = None,
    limit: Optional[int] = None,
    max_limit: int = 200,
) -> Dict[str, Any]:
    """Execute a paginated query returning a standard pagination envelope."""
    effective_limit = min(max(limit or page_size or 25, 1), max_limit)
    if skip is not None and skip > 0:
        effective_skip = skip
        effective_page = (effective_skip // effective_limit) + 1
    else:
        effective_page = max(page or 1, 1)
        effective_skip = (effective_page - 1) * effective_limit

    total = collection.count_documents(query)
    total_pages = max(1, math.ceil(total / effective_limit)) if total > 0 else 1

    cursor = collection.find(query, projection or {"_id": 0})
    if sort:
        cursor = cursor.sort(sort)
    cursor = cursor.skip(effective_skip).limit(effective_limit)
    items = list(cursor)

    return {
        "total": total,
        "page": effective_page,
        "page_size": effective_limit,
        "total_pages": total_pages,
        "has_next": effective_page < total_pages,
        "has_prev": effective_page > 1,
        "skip": effective_skip,
        "limit": effective_limit,
        "records": items,
        "items": items,
    }


class MongoDataRepository:
    def __init__(self) -> None:
        self.client = MongoClient(settings.mongo_uri, serverSelectionTimeoutMS=8000)

    def get_corpus_records(
        self,
        release: str = "v4_1",
        split: Optional[str] = None,
        domain: Optional[str] = None,
        dialect: Optional[str] = None,
        status: Optional[str] = None,
        search: Optional[str] = None,
        page: int = 1,
        page_size: int = 25,
        limit: Optional[int] = None,
        skip: Optional[int] = None,
    ) -> Dict[str, Any]:
        """Query sentence pairs from a release database with server-side pagination."""
        clean_rel = str(release or "v4_1").strip().replace(".", "_")
        if clean_rel.startswith("garhwali_mt_"):
            clean_rel = clean_rel[len("garhwali_mt_"):]
        db_name = f"garhwali_mt_{clean_rel}"
        db = self.client[db_name]
        col = db["sentence_pairs"]

        query: Dict[str, Any] = {}
        if split and split != "all":
            query["split"] = split
        if domain and domain != "all":
            query["domain"] = domain
        if dialect and dialect != "all":
            query["dialect"] = dialect
        if status and status != "all":
            query["quality_status"] = status
        if search and search.strip():
            s = search.strip()
            query["$or"] = [
                {"pair_id": {"$regex": s, "$options": "i"}},
                {"source": {"$regex": s, "$options": "i"}},
                {"target": {"$regex": s, "$options": "i"}},
                {"source_text_raw": {"$regex": s, "$options": "i"}},
                {"target_text_raw": {"$regex": s, "$options": "i"}},
            ]

        res = paginate_query(
            collection=col,
            query=query,
            projection={"_id": 0},
            sort=[("pair_id", ASCENDING)],
            page=page,
            page_size=page_size,
            skip=skip,
            limit=limit or (50 if page is None and skip is not None else None),
        )
        res["release"] = release
        return res

    def get_grammar_rules(self) -> List[Dict[str, Any]]:
        """Get all grammar rules from garhwali_mt_linguistics."""
        db = self.client["garhwali_mt_linguistics"]
        return list(db.grammar_rules.find({}, {"_id": 0}).sort("rule_id", ASCENDING))

    def get_morphology_paradigms(self) -> List[Dict[str, Any]]:
        """Get all morphology paradigms from garhwali_mt_linguistics."""
        db = self.client["garhwali_mt_linguistics"]
        return list(db.morphology_paradigms.find({}, {"_id": 0}).sort("id", ASCENDING))

    def get_lexicon(
        self,
        search: Optional[str] = None,
        page: int = 1,
        page_size: int = 25,
        limit: Optional[int] = None,
        skip: Optional[int] = None,
    ) -> Dict[str, Any]:
        """Get paginated lexemes from garhwali_mt_linguistics."""
        db = self.client["garhwali_mt_linguistics"]
        col = db["lexicon_master"]
        query: Dict[str, Any] = {}
        if search and search.strip():
            s = search.strip()
            query["$or"] = [
                {"lemma_gbm_deva": {"$regex": s, "$options": "i"}},
                {"hindi_glosses": {"$regex": s, "$options": "i"}},
                {"english_gloss": {"$regex": s, "$options": "i"}},
            ]

        return paginate_query(
            collection=col,
            query=query,
            projection={"_id": 0},
            sort=[("lemma_gbm_deva", ASCENDING)],
            page=page,
            page_size=page_size,
            skip=skip,
            limit=limit,
        )

    def get_sources_provenance(self) -> List[Dict[str, Any]]:
        """Get all source registry items from garhwali_mt_catalog."""
        db = self.client["garhwali_mt_catalog"]
        return list(db.source_registry.find({}, {"_id": 0}))

    def get_dataset_releases(self) -> List[Dict[str, Any]]:
        """Get all release catalog records."""
        db = self.client["garhwali_mt_catalog"]
        releases = []
        for doc in db.dataset_releases.find({}):
            doc_id = doc.pop("_id", None)
            if "release_id" not in doc:
                doc["release_id"] = doc_id
            releases.append(doc)
        return releases

    def get_model_registry(self) -> List[Dict[str, Any]]:
        """Get registered model checkpoints from garhwali_mt_platform."""
        db = self.client["garhwali_mt_platform"]
        return list(db.model_registry.find({}, {"_id": 0}))

    def get_diagnostic_slices(
        self,
        phenomenon: Optional[str] = None,
        page: int = 1,
        page_size: int = 25,
        limit: Optional[int] = None,
        skip: Optional[int] = None,
    ) -> Dict[str, Any]:
        """Get paginated diagnostic test cases from garhwali_mt_benchmarks."""
        db = self.client["garhwali_mt_benchmarks"]
        query = {}
        if phenomenon and phenomenon != "all":
            query["slice_name"] = phenomenon
        return paginate_query(
            collection=db.diagnostic_slices,
            query=query,
            projection={"_id": 0},
            sort=[("slice_name", ASCENDING), ("pair_id", ASCENDING)],
            page=page,
            page_size=page_size,
            skip=skip,
            limit=limit,
        )

    def get_evaluation_reports(self) -> List[Dict[str, Any]]:
        """Get multi-model evaluation reports from garhwali_mt_benchmarks."""
        db = self.client["garhwali_mt_benchmarks"]
        return list(db.evaluation_reports.find({}, {"_id": 0}))

    def get_challenge_pool(
        self,
        category: Optional[str] = None,
        page: int = 1,
        page_size: int = 25,
        limit: Optional[int] = None,
        skip: Optional[int] = None,
    ) -> Dict[str, Any]:
        """Get paginated challenge benchmark items from garhwali_mt_benchmarks."""
        db = self.client["garhwali_mt_benchmarks"]
        query = {}
        if category and category != "all":
            query["category"] = category
        return paginate_query(
            collection=db.challenge_pool,
            query=query,
            projection={"_id": 0},
            sort=[("item_id", ASCENDING)],
            page=page,
            page_size=page_size,
            skip=skip,
            limit=limit,
        )

    def get_platform_users(self) -> List[Dict[str, Any]]:
        """Get active users and reviewer roles from garhwali_mt_platform."""
        db = self.client["garhwali_mt_platform"]
        return list(db.users.find({}, {"_id": 0}))

    def get_adjudication_ledger(
        self,
        page: int = 1,
        page_size: int = 25,
        limit: Optional[int] = None,
        skip: Optional[int] = None,
    ) -> Dict[str, Any]:
        """Get paginated adjudicated records from garhwali_mt_v4_1."""
        db = self.client["garhwali_mt_v4_1"]
        col = db["adjudication_ledger"]
        return paginate_query(
            collection=col,
            query={},
            projection={"_id": 0},
            sort=[("adjudicated_at", DESCENDING), ("pair_id", ASCENDING)],
            page=page,
            page_size=page_size,
            skip=skip,
            limit=limit,
        )


data_repo = MongoDataRepository()

