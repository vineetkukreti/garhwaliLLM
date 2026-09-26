"""FastAPI authentication dependencies and role-based access control."""
from __future__ import annotations

from typing import Any, Callable, Optional
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from ..core.security import decode_access_token
from ..repository.user_repo import user_repo

bearer_scheme = HTTPBearer(auto_error=False)


def get_optional_user(
    auth: Optional[HTTPAuthorizationCredentials] = Depends(bearer_scheme)
) -> Optional[dict[str, Any]]:
    """Extract user payload if valid Bearer token provided, else None."""
    if not auth or not auth.credentials:
        return None

    payload = decode_access_token(auth.credentials)
    if not payload:
        return None

    user_id = payload.get("user_id")
    if not user_id:
        return None

    # Load fresh user state from repository
    user = user_repo.get_by_id(user_id)
    if not user or user.get("status", "active") != "active":
        return None

    return user


def get_current_user(
    auth: Optional[HTTPAuthorizationCredentials] = Depends(bearer_scheme)
) -> dict[str, Any]:
    """Require valid authenticated user or raise 401 Unauthorized."""
    if not auth or not auth.credentials:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required. Please provide a valid Bearer token.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    payload = decode_access_token(auth.credentials)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired session token. Please log in again.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user_id = payload.get("user_id")
    user = user_repo.get_by_id(user_id) if user_id else None
    if not user or user.get("status", "active") != "active":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User account not found or inactive.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    return user


def require_role(allowed_roles: list[str]) -> Callable:
    """Dependency factory requiring user to possess one of the allowed roles."""
    def role_checker(current_user: dict[str, Any] = Depends(get_current_user)) -> dict[str, Any]:
        user_role = current_user.get("role", "explorer")
        if user_role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Access denied. Requires one of roles: {', '.join(allowed_roles)} (current role: {user_role}).",
            )
        return current_user

    return role_checker
