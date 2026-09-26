"""MongoDB-backed user repository with bcrypt password hashing."""
from __future__ import annotations
from datetime import datetime, timezone
from typing import Any, Optional
from uuid import uuid4

from pymongo import MongoClient
from pymongo.errors import PyMongoError
try:
    from bson import ObjectId
except ImportError:
    ObjectId = None  # type: ignore
from ..config import settings


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


from ..core.security import hash_password as _hash_password, check_password as _check_password


# Default zone/route maps per role
_ZONE_MAP = {
    "admin": ["Zone A", "Zone B", "Zone C", "Zone D"],
    "reviewer": ["Zone A", "Zone B", "Zone C"],
    "explorer": ["Zone A", "Zone B"],
}

_ROUTES_MAP = {
    "admin": [
        "dashboard", "queue", "review", "lexicon", "morphology", "grammar",
        "playground", "benchmark", "comparison-model", "annotate",
        "explorer", "sources", "blind", "comparison", "adjudication",
        "audit", "analytics", "import", "users", "taxonomy", "release",
        "voice", "vision", "copilot", "settings", "apikeys", "preferences",
        "access", "workflow", "workspaces", "export", "states", "matrix", "ux-review",
        "portal", "about", "contact", "manifesto", "research", "login",
    ],
    "reviewer": [
        "dashboard", "queue", "review", "blind", "adjudication",
        "lexicon", "morphology", "grammar", "copilot", "preferences",
        "workflow", "workspaces", "explorer",
        "portal", "about", "contact", "manifesto", "research", "login",
    ],
    "explorer": [
        "dashboard", "annotate", "voice", "vision",
        "preferences", "workflow", "workspaces", "explorer",
        "portal", "about", "contact", "manifesto", "research", "login",
    ],
}

_HOME_MAP = {"admin": "dashboard", "reviewer": "queue", "explorer": "annotate"}


class MongoUserRepository:
    def __init__(self) -> None:
        self.client = MongoClient(settings.mongo_uri, serverSelectionTimeoutMS=8000)
        self.database = self.client[settings.mongo_db_name]
        self.client.admin.command("ping")
        self.users = self.database.users
        self._ensure_indexes()
        self._seed_users()

    def _ensure_indexes(self) -> None:
        try:
            self.users.create_index("username", unique=True, sparse=True)
        except Exception:
            pass
        try:
            self.users.create_index("email", unique=True, sparse=True)
        except Exception:
            pass
        try:
            self.users.create_index("role")
        except Exception:
            pass

    def _seed_users(self) -> None:
        """Seed the 4 default users if they don't exist."""
        seed = [
            {
                "_id": "usr-admin-vineet",
                "username": "vineet",
                "email": "vineetkukreti34@gmail.com",
                "password_hash": _hash_password("vineet"),
                "name": "Vineet Kukreti",
                "role": "admin",
                "role_title": "Founder & Lead AI Architect",
                "department": "Core Infrastructure",
                "avatar_initials": "VK",
                "avatar_color": "coral",
                "zone_access": _ZONE_MAP["admin"],
                "allowed_routes": _ROUTES_MAP["admin"],
                "home_route": "dashboard",
                "bio": "Lead researcher & creator of Kafal AI Garhwali Neural MT platform. Full administrative and deployment authority.",
                "native_dialect": "srinagariya",
                "dialect_fluency": "native",
                "affiliation": "BITS Pilani",
                "specializations": ["NMT", "Garhwali Morphology"],
                "status": "active",
                "created_at": utcnow(),
                "updated_at": utcnow(),
                "last_login_at": None,
            },
            {
                "_id": "usr-rev-anita",
                "username": "anita",
                "email": "anita.sharma@kafal.org",
                "password_hash": _hash_password("anita"),
                "name": "Anita Sharma",
                "role": "reviewer",
                "role_title": "Senior Bilingual Native Reviewer",
                "department": "Linguistic Review & Adjudication Desk",
                "avatar_initials": "AS",
                "avatar_color": "violet",
                "zone_access": _ZONE_MAP["reviewer"],
                "allowed_routes": _ROUTES_MAP["reviewer"],
                "home_route": "queue",
                "bio": "Native Srinagariya and Pauri Garhwali speaker. Accredited bilingual reviewer and adjudication desk senior editor.",
                "native_dialect": "srinagariya",
                "dialect_fluency": "native",
                "affiliation": "Kafal AI",
                "specializations": ["Bilingual Review", "Adjudication"],
                "status": "active",
                "created_at": utcnow(),
                "updated_at": utcnow(),
                "last_login_at": None,
            },
            {
                "_id": "usr-contrib-priya",
                "username": "priya",
                "email": "priya.rawat@kafal.org",
                "password_hash": _hash_password("priya"),
                "name": "Priya Rawat",
                "role": "explorer",
                "role_title": "Native Garhwali Community Contributor",
                "department": "Community Corpus Collection & Folk Speech Studio",
                "avatar_initials": "PR",
                "avatar_color": "blue",
                "zone_access": _ZONE_MAP["explorer"],
                "allowed_routes": _ROUTES_MAP["explorer"],
                "home_route": "annotate",
                "bio": "Native Tehri Garhwali contributor. Transcribes folk narratives, village audio, and dialect speech samples.",
                "native_dialect": "tehriyali",
                "dialect_fluency": "native",
                "affiliation": "Community Volunteer",
                "specializations": ["Transcription", "Folk Narratives"],
                "status": "active",
                "created_at": utcnow(),
                "updated_at": utcnow(),
                "last_login_at": None,
            },
            {
                "_id": "usr-res-amit",
                "username": "amit",
                "email": "amit.negi@hnbgu.ac.in",
                "password_hash": _hash_password("amit"),
                "name": "Dr. Amit Negi",
                "role": "reviewer",
                "role_title": "Academic Dialectologist & Phonologist",
                "department": "HNB Garhwal University Linguistics Dept",
                "avatar_initials": "AN",
                "avatar_color": "amber",
                "zone_access": _ZONE_MAP["reviewer"],
                "allowed_routes": _ROUTES_MAP["reviewer"],
                "home_route": "lexicon",
                "bio": "Ph.D. in Central Pahari Phonetics. Leads morphology rule verification and lexeme etymology verification.",
                "native_dialect": "srinagariya",
                "dialect_fluency": "native",
                "affiliation": "HNB Garhwal University",
                "specializations": ["Phonetics", "Morphology"],
                "status": "active",
                "created_at": utcnow(),
                "updated_at": utcnow(),
                "last_login_at": None,
            },
        ]
        for user in seed:
            try:
                existing = self.users.find_one({"$or": [{"_id": user["_id"]}, {"username": user["username"]}]})
                if not existing:
                    self.users.insert_one(user)
                elif "password_hash" not in existing:
                    self.users.update_one({"_id": existing["_id"]}, {"$set": {"password_hash": user["password_hash"]}})
            except Exception:
                pass

    # ── Public API ──────────────────────────────────────────────────────

    def _safe_user(self, doc: dict[str, Any]) -> dict[str, Any]:
        """Strip password_hash before returning to API layer."""
        if doc:
            doc.pop("password_hash", None)
        return doc

    def authenticate(self, identifier: str, password: str) -> Optional[dict[str, Any]]:
        """Authenticate by username or email. Returns user dict (no password) or None."""
        clean = identifier.strip().lower()
        user = self.users.find_one({"username": clean})
        if not user:
            user = self.users.find_one({"email": {"$regex": f"^{clean}$", "$options": "i"}})
        if not user:
            return None
        if not _check_password(password, user.get("password_hash", "")):
            return None
        self.record_login(user["_id"])
        return self._safe_user({k: v for k, v in user.items()})

    def get_by_id(self, user_id: str) -> Optional[dict[str, Any]]:
        query_conditions: list[dict[str, Any]] = [
            {"_id": user_id},
            {"user_id": user_id},
            {"username": user_id},
        ]
        if ObjectId:
            try:
                query_conditions.append({"_id": ObjectId(user_id)})
            except Exception:
                pass
        doc = self.users.find_one({"$or": query_conditions}, {"password_hash": 0})
        return doc

    def get_by_username(self, username: str) -> Optional[dict[str, Any]]:
        doc = self.users.find_one({"username": username}, {"password_hash": 0})
        return doc

    def get_all(self) -> list[dict[str, Any]]:
        return list(self.users.find({}, {"password_hash": 0}).sort("created_at", 1))

    def create_user(
        self,
        username: str,
        email: str,
        password: str,
        name: str,
        role: str = "explorer",
        **extra: Any,
    ) -> dict[str, Any]:
        """Create a new user account."""
        user_id = f"usr-{role[:3]}-{username}"
        now = utcnow()
        doc = {
            "_id": user_id,
            "username": username.lower().strip(),
            "email": email.lower().strip(),
            "password_hash": _hash_password(password),
            "name": name,
            "role": role,
            "role_title": extra.get("role_title", role.title()),
            "department": extra.get("department", ""),
            "avatar_initials": "".join(w[0].upper() for w in name.split()[:2]),
            "avatar_color": extra.get("avatar_color", "blue"),
            "zone_access": _ZONE_MAP.get(role, _ZONE_MAP["explorer"]),
            "allowed_routes": _ROUTES_MAP.get(role, _ROUTES_MAP["explorer"]),
            "home_route": _HOME_MAP.get(role, "dashboard"),
            "bio": extra.get("bio", ""),
            "native_dialect": extra.get("native_dialect", ""),
            "dialect_fluency": extra.get("dialect_fluency", ""),
            "affiliation": extra.get("affiliation", ""),
            "specializations": extra.get("specializations", []),
            "status": "active",
            "created_at": now,
            "updated_at": now,
            "last_login_at": None,
        }
        self.users.insert_one(doc)
        return self._safe_user(doc)

    def update_user(self, user_id: str, updates: dict[str, Any]) -> Optional[dict[str, Any]]:
        """Update user fields. Does NOT allow updating password via this method."""
        updates.pop("password_hash", None)
        updates.pop("password", None)
        updates["updated_at"] = utcnow()
        result = self.users.find_one_and_update(
            {"_id": user_id},
            {"$set": updates},
            projection={"password_hash": 0},
            return_document=True,
        )
        return result

    def record_login(self, user_id: str) -> None:
        self.users.update_one({"_id": user_id}, {"$set": {"last_login_at": utcnow()}})


# Module-level singleton
try:
    user_repo = MongoUserRepository()
except PyMongoError as exc:
    raise RuntimeError(f"MongoDB is required for user persistence: {exc}") from exc
