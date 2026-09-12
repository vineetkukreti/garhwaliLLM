from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from .importer import import_project
from .repository import MongoRepository
from .service import ReviewService


def main() -> None:
    parser = argparse.ArgumentParser(description="Safely preview or import Garhwali review records into MongoDB")
    parser.add_argument("--project-root", required=True, type=Path)
    parser.add_argument("--commit", action="store_true", help="Write after reviewing a dry run")
    args = parser.parse_args()
    uri = os.environ.get("MONGO_URI")
    if not uri: parser.error("MONGO_URI is required; this command never guesses a database")
    service = ReviewService(MongoRepository(uri, os.getenv("MONGO_DATABASE", "garhwali_review")))
    service.bootstrap()
    report = import_project(service.repo, args.project_root.resolve(), commit=args.commit)
    print(json.dumps({"mode": "commit" if args.commit else "dry-run", **report.as_dict()}, indent=2))


if __name__ == "__main__": main()
