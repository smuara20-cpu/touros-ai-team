from contextlib import contextmanager
import psycopg
from .config import settings

@contextmanager
def connection():
    if not settings.database_url:
        raise RuntimeError("DATABASE_URL is not configured")
    with psycopg.connect(settings.database_url, connect_timeout=5) as conn:
        yield conn
