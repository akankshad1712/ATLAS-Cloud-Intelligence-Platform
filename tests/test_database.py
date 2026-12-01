
import runpy

import pytest

import atlas_api.database as database


def test_database_url_missing(monkeypatch):
    original_getenv = database.os.getenv

    def fake_getenv(key, default=None):
        if key == "DATABASE_URL":
            return None
        return original_getenv(key, default)

    monkeypatch.setattr(database.os, "getenv", fake_getenv)

    with pytest.raises(RuntimeError, match="DATABASE_URL is missing"):
        runpy.run_path(database.__file__)


def test_database_connection_success(monkeypatch):
    class FakeConnection:
        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc_value, traceback):
            return False

        def execute(self, statement):
            return None

    class FakeEngine:
        def connect(self):
            return FakeConnection()

    monkeypatch.setattr(database, "engine", FakeEngine())

    assert database.check_database_connection() is True
