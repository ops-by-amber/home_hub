"""Local-only smoke tests. Use a disposable database, never household data."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient

from app import database
from app.main import app


class HomeHubSmokeTests(unittest.TestCase):
    def test_health_and_dashboard(self):
        with TestClient(app) as client:
            self.assertEqual(client.get("/health").status_code, 200)
            dashboard = client.get("/api/dashboard/today")
            self.assertEqual(dashboard.status_code, 200)
            self.assertEqual(
                [section["id"] for section in dashboard.json()["sections"]],
                ["today", "calendar", "tasks", "notes", "weather", "transit"],
            )

    def test_database_health_is_local_and_does_not_expose_paths(self):
        with tempfile.TemporaryDirectory() as directory:
            local = Path(directory)
            with patch.object(database, "DATA_DIR", local), patch.object(
                database, "DATABASE_PATH", local / "test.sqlite3"
            ), TestClient(app) as client:
                response = client.get("/health/database")
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.json(), {
                    "status": "ok", "database": "sqlite", "schema_version": "1",
                })
                with database.get_connection() as con:
                    self.assertEqual(con.execute("PRAGMA foreign_keys").fetchone()[0], 1)
                    self.assertEqual(con.execute(
                        "SELECT value FROM app_metadata WHERE key='schema_version'"
                    ).fetchone()[0], "1")
