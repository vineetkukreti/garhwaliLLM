"""Authentication routes for login, session issuance, and user profile."""
from __future__ import annotations

from typing import Any, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from ...core.security import create_access_token
from ...repository.user_repo import user_repo
from ..auth import get_current_user

router = APIRouter(prefix="/v1/auth", tags=["Authentication & Access Control"])


class LoginRequest(BaseModel):
    identifier: Optional[str] = Field(None, description="Username or email address")
    username: Optional[str] = Field(None, description="Username or email address")
    password: str = Field(..., description="Account password")


class LoginResponse(BaseModel):
    ok: bool = True
    access_token: str
    token_type: str = "bearer"
    user: dict[str, Any]


def _serialize_doc(doc: dict[str, Any]) -> dict[str, Any]:
    out = {}
    for k, v in doc.items():
        if hasattr(v, "isoformat"):
            out[k] = v.isoformat()
        elif not isinstance(v, (str, int, float, bool, list, dict, type(None))):
            out[k] = str(v)
        elif isinstance(v, dict):
            out[k] = _serialize_doc(v)
        else:
            out[k] = v
    return out


@router.post("/login", response_model=LoginResponse)
def login(body: LoginRequest) -> LoginResponse:
    """Authenticate user with username/email and password, issuing a signed bearer session token."""
    login_id = (body.identifier or body.username or "").strip()
    if not login_id:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Identifier or username is required.",
        )
    user = user_repo.authenticate(login_id, body.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials. Please check your username/email and password.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    clean_user = _serialize_doc(user)
    token = create_access_token({
        "user_id": str(user.get("_id")),
        "username": str(user.get("username")),
        "role": str(user.get("role", "explorer")),
    })

    return LoginResponse(
        ok=True,
        access_token=token,
        token_type="bearer",
        user=clean_user,
    )


@router.get("/me")
def get_current_profile(current_user: dict[str, Any] = Depends(get_current_user)) -> dict[str, Any]:
    """Retrieve profile of currently authenticated user."""
    return _serialize_doc(current_user)


@router.post("/logout")
def logout() -> dict[str, Any]:
    """Client-side token disposal confirmation."""
    return {"ok": True, "message": "Logged out successfully."}
