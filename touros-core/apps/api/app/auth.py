from functools import lru_cache
import jwt
from jwt import PyJWKClient
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from .config import settings

bearer = HTTPBearer(auto_error=True)

@lru_cache(maxsize=1)
def jwks_client():
    if not settings.supabase_url:
        raise RuntimeError("SUPABASE_URL is not configured")
    return PyJWKClient(f"{settings.supabase_url.rstrip('/')}/auth/v1/.well-known/jwks.json")

def current_user(credentials: HTTPAuthorizationCredentials = Depends(bearer)):
    try:
        token = credentials.credentials
        signing_key = jwks_client().get_signing_key_from_jwt(token)
        issuer = settings.supabase_jwt_issuer or f"{settings.supabase_url.rstrip('/')}/auth/v1"
        claims = jwt.decode(
            token,
            signing_key.key,
            algorithms=["ES256", "RS256", "EdDSA"],
            audience=settings.supabase_jwt_audience,
            issuer=issuer,
            options={"require": ["exp", "iat", "sub", "iss", "aud"]},
        )
        return {"user_id": claims["sub"], "claims": claims}
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or expired access token")
