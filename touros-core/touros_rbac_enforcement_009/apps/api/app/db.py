from contextlib import contextmanager
import json
from typing import Iterator

import psycopg
from psycopg.rows import dict_row

from .config import settings


@contextmanager
def connection(user: dict) -> Iterator[psycopg.Connection]:
    """Open a tenant-scoped DB transaction under the authenticated DB role.

    DATABASE_URL is a private server-side PostgreSQL connection credential.
    The API verifies the Supabase JWT first, then places only verified claims in
    transaction-local request settings and SET LOCAL ROLE authenticated so RLS
    and auth.uid() are evaluated for the caller rather than as postgres.
    """
    if not settings.database_url:
        raise RuntimeError("DATABASE_URL is not configured")

    claims = user.get("claims") or {}
    user_id = user.get("user_id")
    if not user_id:
        raise RuntimeError("Verified user identity is required")

    with psycopg.connect(
        settings.database_url,
        connect_timeout=5,
        row_factory=dict_row,
    ) as conn:
        # psycopg connection context has an active transaction; LOCAL settings
        # are cleared automatically at commit/rollback.
        conn.execute("SET LOCAL ROLE authenticated")
        conn.execute(
            "SELECT set_config('request.jwt.claim.sub', %s, true)",
            (str(user_id),),
        )
        conn.execute(
            "SELECT set_config('request.jwt.claims', %s, true)",
            (json.dumps(claims, separators=(",", ":")),),
        )
        yield conn
