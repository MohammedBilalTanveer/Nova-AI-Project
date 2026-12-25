import pytest
from sqlalchemy import create_engine

from app.db.database import normalize_database_url


@pytest.mark.parametrize(
    ("url", "expected"),
    [
        ("postgres://user:password@localhost/seekhscape", "postgresql+psycopg://user:password@localhost/seekhscape"),
        ("postgresql://user:password@localhost/seekhscape", "postgresql+psycopg://user:password@localhost/seekhscape"),
    ],
)
def test_normalize_bare_postgresql_urls(url: str, expected: str) -> None:
    assert normalize_database_url(url) == expected


@pytest.mark.parametrize(
    "url",
    [
        "postgresql+psycopg://user:password@localhost/seekhscape",
        "sqlite:///./data/seekhscape.db",
        "sqlite:///:memory:",
    ],
)
def test_normalize_preserves_urls_with_driver_or_sqlite(url: str) -> None:
    assert normalize_database_url(url) == url


def test_normalized_postgresql_engine_uses_psycopg_without_connecting() -> None:
    url = normalize_database_url("postgresql://user:password@localhost/seekhscape")
    engine = create_engine(url)
    try:
        assert engine.dialect.name == "postgresql"
        assert engine.dialect.driver == "psycopg"
    finally:
        engine.dispose()
