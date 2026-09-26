"""Security utilities for JWT / HMAC authentication and password verification."""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import time
from typing import Any, Optional
from ..config import settings

# 24 hour token expiration by default
DEFAULT_EXPIRATION_SECONDS = 86400 * 7


def _get_secret_key() -> bytes:
    key = getattr(settings, "secret_key", None) or "kafal-ai-production-secret-key-2026-secure"
    return key.encode("utf-8")


def hash_password(plain: str) -> str:
    """Hash password using PBKDF2-HMAC-SHA256 (compatible with Python standard library)."""
    import secrets
    salt = secrets.token_hex(16)
    derived = hashlib.pbkdf2_hmac("sha256", plain.encode("utf-8"), salt.encode("utf-8"), 100_000)
    return f"pbkdf2_sha256${salt}${derived.hex()}"


def check_password(plain: str, stored_hash: str) -> bool:
    """Verify password against bcrypt or PBKDF2-HMAC-SHA256 hash."""
    if not stored_hash or not plain:
        return False

    # Check for bcrypt format ($2b$, $2a$, $2y$)
    if stored_hash.startswith(("$2a$", "$2b$", "$2y$")):
        try:
            import bcrypt
            return bcrypt.checkpw(plain.encode("utf-8"), stored_hash.encode("utf-8"))
        except Exception:
            pass

    # Check for PBKDF2 format
    if stored_hash.startswith("pbkdf2_sha256$"):
        parts = stored_hash.split("$")
        if len(parts) == 3:
            salt, expected_hex = parts[1], parts[2]
            derived = hashlib.pbkdf2_hmac("sha256", plain.encode("utf-8"), salt.encode("utf-8"), 100_000)
            return hmac.compare_digest(derived.hex(), expected_hex)

    # Legacy or seeded plaintext match fallback during migration (will be re-hashed)
    return hmac.compare_digest(plain, stored_hash)


def create_access_token(payload: dict[str, Any], expires_in: int = DEFAULT_EXPIRATION_SECONDS) -> str:
    """Create a tamper-proof HMAC-SHA256 signed bearer token."""
    header = {"alg": "HS256", "typ": "JWT"}
    now = int(time.time())
    full_payload = {
        **payload,
        "iat": now,
        "exp": now + expires_in,
    }

    header_b64 = base64.urlsafe_b64encode(json.dumps(header, separators=(",", ":")).encode("utf-8")).rstrip(b"=").decode("ascii")
    payload_b64 = base64.urlsafe_b64encode(json.dumps(full_payload, separators=(",", ":")).encode("utf-8")).rstrip(b"=").decode("ascii")

    signing_input = f"{header_b64}.{payload_b64}".encode("ascii")
    signature = hmac.new(_get_secret_key(), signing_input, hashlib.sha256).digest()
    sig_b64 = base64.urlsafe_b64encode(signature).rstrip(b"=").decode("ascii")

    return f"{header_b64}.{payload_b64}.{sig_b64}"


def decode_access_token(token: str) -> Optional[dict[str, Any]]:
    """Verify and decode an HMAC-SHA256 bearer token. Returns None if invalid or expired."""
    try:
        parts = token.strip().split(".")
        if len(parts) != 3:
            return None

        header_b64, payload_b64, sig_b64 = parts
        signing_input = f"{header_b64}.{payload_b64}".encode("ascii")

        # Verify signature
        expected_sig = hmac.new(_get_secret_key(), signing_input, hashlib.sha256).digest()
        # Pad base64 for decoding
        rem = len(sig_b64) % 4
        padded_sig = sig_b64 + ("=" * (4 - rem) if rem else "")
        actual_sig = base64.urlsafe_b64decode(padded_sig.encode("ascii"))

        if not hmac.compare_digest(expected_sig, actual_sig):
            return None

        # Decode payload
        rem_payload = len(payload_b64) % 4
        padded_payload = payload_b64 + ("=" * (4 - rem_payload) if rem_payload else "")
        payload_bytes = base64.urlsafe_b64decode(padded_payload.encode("ascii"))
        payload = json.loads(payload_bytes.decode("utf-8"))

        # Check expiration
        exp = payload.get("exp")
        if exp and int(time.time()) > exp:
            return None

        return payload
    except Exception:
        return None
