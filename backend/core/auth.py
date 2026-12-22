"""Single-owner deployment access control. Never trust a client-supplied user ID."""
import secrets
from fastapi import Header, HTTPException, Query
from core.config import settings

def require_api_key(x_api_key: str | None = Header(default=None)) -> None:
    expected = settings.NEUROX_API_KEY.get_secret_value()
    if not x_api_key or not secrets.compare_digest(x_api_key.encode(), expected.encode()):
        raise HTTPException(status_code=401, detail="Invalid or missing API key")

def require_owner(user_id: int) -> None:
    if user_id != settings.NEUROX_USER_ID:
        raise HTTPException(status_code=403, detail="User not authorized")

def require_query_owner(user_id: int = Query(gt=0)) -> None:
    require_owner(user_id)
