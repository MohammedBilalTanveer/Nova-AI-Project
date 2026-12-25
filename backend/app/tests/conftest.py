"""Shared test setup: temp SQLite DB, no provider keys, no real AI calls."""

import os
import tempfile
from pathlib import Path

_TMP = Path(tempfile.mkdtemp(prefix="seekhscape-tests-"))
os.environ["DATABASE_URL"] = f"sqlite:///{(_TMP / 'test.db').as_posix()}"
for _key in ("OPENAI_API_KEY", "GEMINI_API_KEY", "WISPR_ORG_API_KEY"):
    os.environ[_key] = ""
os.environ["OPENAI_ENABLED"] = "false"
os.environ["WISPR_API_ENABLED"] = "false"
os.environ["LLM_PROVIDER"] = "rules"

import pytest
from fastapi.testclient import TestClient

from app.core import limits
from app.main import app


@pytest.fixture(autouse=True)
def _clear_limiters():
    limits.ROUTES.clear()
    limits.AI_BUDGET.clear()
    for value in vars(limits).values():
        for attr in ("_hits", "_events", "_clients"):
            store = getattr(value, attr, None)
            if hasattr(store, "clear"):
                store.clear()
    yield


@pytest.fixture(autouse=True)
def _disable_settings_env_file(monkeypatch):
    from app.core.config import Settings

    monkeypatch.setattr(Settings, "model_config", {**Settings.model_config, "env_file": None})


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client
