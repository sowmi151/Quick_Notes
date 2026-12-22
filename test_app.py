"""Automated API tests. Run with: python -m unittest -v"""
import os
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

# Use a temporary database so tests never touch your real notes.
temp_folder = tempfile.TemporaryDirectory()
os.environ["NOTES_DB"] = os.path.join(temp_folder.name, "test.db")

import app as notes_app


class NotesApiTests(unittest.TestCase):
    def setUp(self):
        self.client = notes_app.app.test_client()
        connection = notes_app.get_connection()
        with connection:
            connection.execute("DELETE FROM notes")
        connection.close()

    def test_starts_empty(self):
        self.assertEqual(self.client.get("/notes").get_json(), [])

    def test_saves_notes_newest_first(self):
        for text in ("first", "second"):
            response = self.client.post("/notes", json={"text": text})
            self.assertEqual(response.status_code, 201)
        notes = self.client.get("/notes").get_json()
        self.assertEqual([n["text"] for n in notes], ["second", "first"])

    def test_rejects_invalid_notes(self):
        for body in ({"text": ""}, {"text": "  \n\t "}, {}, {"text": 5}, [1]):
            response = self.client.post("/notes", json=body)
            self.assertEqual(response.status_code, 400, body)
            self.assertIn("error", response.get_json())
        response = self.client.post("/notes", data="{bad", content_type="application/json")
        self.assertEqual(response.status_code, 400)
        self.assertEqual(self.client.get("/notes").get_json(), [])

    def test_delete_removes_only_that_note(self):
        keep = self.client.post("/notes", json={"text": "keep"}).get_json()
        gone = self.client.post("/notes", json={"text": "gone"}).get_json()
        self.assertEqual(self.client.delete(f"/notes/{gone['id']}").status_code, 200)
        self.assertEqual(self.client.get("/notes").get_json(), [keep])
        self.assertEqual(self.client.delete(f"/notes/{gone['id']}").status_code, 404)

    def test_database_errors_return_json(self):
        with patch.object(notes_app, "get_connection", side_effect=sqlite3.Error):
            for response in (self.client.get("/notes"),
                             self.client.post("/notes", json={"text": "x"}),
                             self.client.delete("/notes/1")):
                self.assertEqual(response.status_code, 500)
                self.assertIn("error", response.get_json())


if __name__ == "__main__":
    unittest.main()
