| Date | Path archived | Reason | Replaced by | Experiments that used it |
| --- | --- | --- | --- | --- |
| 2026-09-06 | pipelines/v3_generation/scripts/ (120 files) -> workflows/data_generation/v3/archive/ | Superseded one-off batch-generation scripts (build_b01..b34, tune/fix/test variants) that produced the released v3 corpus; kept for provenance during repo restructure | scripts/build_splits.py, scripts/check_leakage.py, scripts/validate_corpus.py (canonical versions in scripts/) | v3 dataset generation |
| 2026-09-06 | `pipelines/README.md` → `archive/code/pipelines_README.md` | Documented the pre-refactor `pipelines/` layout, superseded by `workflows/` | `workflows/README.md`, `REPO_RULES.md` §1 | — |
| 2026-09-06 | `data/garhwali_linguistic_extraction_v1/` → `archive/data/` | Second copy of the linguistic extraction; 20 of its 33 files duplicate `resources/`, the rest are superseded rule slices | `resources/`, `data/benchmark/diagnostic/rule_slices/` | V2, V3 generation |
| 2026-09-11 | `app/` → `archive/legacy_app/` | Superseded monolith web app serving raw templates; all routes & endpoints migrated into unified `backend/app/` | `backend/app/`, `backend/run_server.py` | Serving V1-V4 |
| 2026-09-11 | `review_platform/` → `archive/review_platform/` | Standalone prototype review application; consolidated into unified `frontend/` (React+TS) and `backend/` | `frontend/`, `backend/app/` | Human review workflows |
| 2026-09-13 | `screen_design.pen.bak_before_screens_41_44` → `archive/code/` | Temporary snapshot taken before designing screens 41-44 | `screen_design.pen` | UI/UX design exploration |
| 2026-09-13 | `screen_design_test.pen` → `archive/code/` | Experimental canvas used for test designs and layout prototyping | `screen_design.pen` | UI/UX design testing |
