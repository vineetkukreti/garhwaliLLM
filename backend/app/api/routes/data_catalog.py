"""Corpus, Linguistics, and Catalog Data API Endpoints."""

from __future__ import annotations
from typing import Optional
from fastapi import APIRouter, Depends, Query
from ...repository.data_repo import data_repo

router = APIRouter(prefix="/v1", tags=["Data & Linguistics Hub"])


@router.get("/data/records")
def get_corpus_records(
    release: str = Query("v4_1", description="Release version (v1, v2, v3, v4, v4_1)"),
    split: Optional[str] = Query(None, description="Dataset split (train, validation, test)"),
    domain: Optional[str] = Query(None, description="Domain filter"),
    dialect: Optional[str] = Query(None, description="Dialect filter"),
    status: Optional[str] = Query(None, description="Quality status filter"),
    search: Optional[str] = Query(None, description="Search term in source or target"),
    page: int = Query(1, ge=1, description="1-indexed page number"),
    page_size: int = Query(25, ge=1, le=200, description="Items per page"),
    limit: Optional[int] = Query(None, ge=1, le=200, description="Legacy limit alias"),
    skip: Optional[int] = Query(None, ge=0, description="Legacy skip alias"),
):
    """Retrieve filtered, paginated sentence pairs directly from MongoDB."""
    return data_repo.get_corpus_records(
        release=release,
        split=split,
        domain=domain,
        dialect=dialect,
        status=status,
        search=search,
        page=page,
        page_size=page_size,
        limit=limit,
        skip=skip,
    )


@router.get("/linguistics/grammar")
def get_grammar_rules():
    """Retrieve all grammar rules with regex guardrails from garhwali_mt_linguistics."""
    return data_repo.get_grammar_rules()


@router.get("/linguistics/morphology")
def get_morphology_paradigms():
    """Retrieve all verbal and nominal inflection paradigms from garhwali_mt_linguistics."""
    return data_repo.get_morphology_paradigms()


@router.get("/linguistics/lexicon")
def get_lexicon(
    search: Optional[str] = Query(None, description="Search term in Garhwali or Hindi"),
    page: int = Query(1, ge=1, description="1-indexed page number"),
    page_size: int = Query(25, ge=1, le=200, description="Items per page"),
    limit: Optional[int] = Query(None, ge=1, le=500, description="Legacy limit alias"),
    skip: Optional[int] = Query(None, ge=0, description="Legacy skip alias"),
):
    """Retrieve paginated lexemes from garhwali_mt_linguistics."""
    return data_repo.get_lexicon(
        search=search,
        page=page,
        page_size=page_size,
        limit=limit,
        skip=skip,
    )


@router.get("/catalog/sources")
def get_sources():
    """Retrieve sources and provenance registry from garhwali_mt_catalog."""
    return data_repo.get_sources_provenance()


@router.get("/catalog/releases")
def get_releases():
    """Retrieve dataset releases metadata from garhwali_mt_catalog."""
    return data_repo.get_dataset_releases()


@router.get("/models/checkpoints")
def get_model_checkpoints():
    """Retrieve registered models and benchmark metrics from garhwali_mt_platform."""
    return data_repo.get_model_registry()


@router.get("/benchmarks/diagnostic")
def get_diagnostic_slices(
    phenomenon: Optional[str] = Query(None, description="Phenomenon slice name (e.g. copula_present, aspect_habitual)"),
    page: int = Query(1, ge=1, description="1-indexed page number"),
    page_size: int = Query(25, ge=1, le=200, description="Items per page"),
    limit: Optional[int] = Query(None, ge=1, le=500, description="Legacy limit alias"),
    skip: Optional[int] = Query(None, ge=0, description="Legacy skip alias"),
):
    """Retrieve paginated diagnostic test cases from garhwali_mt_benchmarks."""
    return data_repo.get_diagnostic_slices(
        phenomenon=phenomenon,
        page=page,
        page_size=page_size,
        limit=limit,
        skip=skip,
    )


@router.get("/benchmarks/reports")
def get_evaluation_reports():
    """Retrieve evaluation reports from garhwali_mt_benchmarks."""
    return data_repo.get_evaluation_reports()


@router.get("/benchmarks/challenge")
def get_challenge_pool(
    category: Optional[str] = Query(None),
    page: int = Query(1, ge=1, description="1-indexed page number"),
    page_size: int = Query(25, ge=1, le=200, description="Items per page"),
    limit: Optional[int] = Query(None, ge=1, le=300, description="Legacy limit alias"),
    skip: Optional[int] = Query(None, ge=0, description="Legacy skip alias"),
):
    """Retrieve paginated challenge benchmark pool from garhwali_mt_benchmarks."""
    return data_repo.get_challenge_pool(
        category=category,
        page=page,
        page_size=page_size,
        limit=limit,
        skip=skip,
    )


from ..auth import get_current_user


@router.get("/platform/users")
def get_users(_user: dict = Depends(get_current_user)):
    """Retrieve active platform users and roles from garhwali_mt_platform (requires authentication)."""
    return data_repo.get_platform_users()


@router.get("/adjudication/records")
def get_adjudication_records(
    page: int = Query(1, ge=1, description="1-indexed page number"),
    page_size: int = Query(25, ge=1, le=200, description="Items per page"),
    limit: Optional[int] = Query(None, ge=1, le=200, description="Legacy limit alias"),
    skip: Optional[int] = Query(None, ge=0, description="Legacy skip alias"),
):
    """Retrieve paginated adjudicated pairs from garhwali_mt_v4_1."""
    return data_repo.get_adjudication_ledger(
        page=page,
        page_size=page_size,
        limit=limit,
        skip=skip,
    )

