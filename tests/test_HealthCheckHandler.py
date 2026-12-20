import json
import sys

from pathlib import Path
from unittest.mock import AsyncMock, MagicMock

# https://www.tornadoweb.org/en/stable/
import tornado

# Make sure the project root and src are part of the system import path
sys.path.append(f"{Path(__file__).resolve().parent.parent}")
sys.path.append(f"{Path(__file__).resolve().parent.parent}/src")

from src.app import make_app


# https://www.tornadoweb.org/en/stable/testing.html
# https://docs.python.org/3/library/unittest.html#unittest.TestCase
class TestHealthCheckHandler(tornado.testing.AsyncHTTPTestCase):
    def get_app(self):
        # Mock database instance
        mock_database = MagicMock()
        mock_database.name = "mock_collection"

        # Mock collection instance
        mock_collection = MagicMock()
        mock_collection.database = mock_database
        mock_collection.name = "mock_collection"

        # Mock collection find_one method to return a document
        mock_collection.find_one = AsyncMock(return_value={"_id": "mock_document"})

        return make_app(mock_collection=mock_collection, debug=True)

    def test_healthcheck(self):
        # Make the HTTP request
        response = self.fetch("/healthcheck")
        # Check response code for the expected value
        self.assertEqual(response.code, 200)
        # The response body must be in valid JSON format
        response_json = json.loads(response.body)
        print(f"response_json: {response_json!r}")
        # Check response JSON for expected values
        self.assertEqual(response_json.get("okay"), True)
        self.assertIsNotNone(response_json.get("pymongo"))
        self.assertIsNotNone(response_json.get("tornado"))
