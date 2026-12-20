import sys
import unittest

from datetime import datetime, UTC
from pathlib import Path

import pytest

import tornado

# Make sure the project root and src are part of the system import path
sys.path.append(f"{Path(__file__).resolve().parent.parent}")
sys.path.append(f"{Path(__file__).resolve().parent.parent}/src")

from src.mongo_jsonencoder import ExtendedJSONEncoder


# https://docs.python.org/3/library/unittest.html#unittest.TestCase
class TestJSONEncoder(unittest.TestCase):
    def test_encoding_bytes(self):
        encoder = ExtendedJSONEncoder()
        value = encoder.default(b"value")
        print(f"value: {value!r}")
        # Check the query values for expected values
        self.assertEqual(value, "value")

    def test_encoding_datetime(self):
        encoder = ExtendedJSONEncoder()
        dt = datetime.now(tz=UTC)
        dt = dt.replace(microsecond=0)
        value = encoder.default(dt)
        print(f"value: {value!r}")
        # Check the query values for expected values
        self.assertEqual(dt, datetime.fromisoformat(value))

    def test_encoding_NotImplementedError(self):
        encoder = ExtendedJSONEncoder()
        value = encoder.default(NotImplementedError("value"))
        print(f"value: {value!r}")
        # Check the query values for expected values
        self.assertEqual(value, "value")

    def test_encoding_ValueError(self):
        encoder = ExtendedJSONEncoder()
        value = encoder.default(ValueError("value"))
        print(f"value: {value!r}")
        # Check the query values for expected values
        self.assertEqual(value, "value")

    @pytest.mark.skip(reason="Not implemented yet")
    def test_pymongo_results_DeleteResult(self):
        raise NotImplementedError("...work to do!")

    @pytest.mark.skip(reason="Not implemented yet")
    def test_pymongo_results_InsertOneResult(self):
        raise NotImplementedError("...work to do!")

    @pytest.mark.skip(reason="Not implemented yet")
    def test_bson_errors_InvalidId(self):
        raise NotImplementedError("...work to do!")

    @pytest.mark.skip(reason="Not implemented yet")
    def test_bson_objectid_ObjectId(self):
        raise NotImplementedError("...work to do!")

    @pytest.mark.skip(reason="Not implemented yet")
    def test_ppymongo_errors_OperationFailure(self):
        raise NotImplementedError("...work to do!")

    @pytest.mark.skip(reason="Not implemented yet")
    def test_bson_timestamp_Timestamp(self):
        raise NotImplementedError("...work to do!")

    @pytest.mark.skip(reason="Not implemented yet")
    def test_pymongo_results_UpdateResult(self):
        raise NotImplementedError("...work to do!")

    def test_tornado_httpclient_HTTPClientError(self):
        encoder = ExtendedJSONEncoder()
        value = encoder.default(tornado.httpclient.HTTPClientError(600))
        print(f"value: {value!r}")
        # Check the query values for expected values
        self.assertEqual(value, {"code": 600, "reason": "-"})

    def test_tornado_httpclient_HTTPRequest(self):
        encoder = ExtendedJSONEncoder()
        value = encoder.default(tornado.httpclient.HTTPRequest("/"))
        print(f"value: {value!r}")
        # Check the query values for expected values
        self.assertIsInstance(value, dict)

    def test_tornado_httpclient_HTTPResponse(self):
        encoder = ExtendedJSONEncoder()
        value = encoder.default(
            tornado.httpclient.HTTPResponse(tornado.httpclient.HTTPRequest("/"), 600)
        )
        print(f"value: {value!r}")
        # Check the query values for expected values
        self.assertIsInstance(value, dict)

    def test_tornado_httputil_HTTPHeaders(self):
        encoder = ExtendedJSONEncoder()
        value = encoder.default(tornado.httputil.HTTPHeaders())
        print(f"value: {value!r}")
        # Check the query values for expected values
        self.assertIsInstance(value, dict)

    def test_tornado_httputil_HTTPServerRequest(self):
        encoder = ExtendedJSONEncoder()
        start_line = tornado.httputil.parse_request_start_line("GET /test HTTP/1.1")
        headers = tornado.httputil.HTTPHeaders({"Host": "test"})
        http_server_request = tornado.httputil.HTTPServerRequest(
            headers=headers, start_line=start_line
        )
        value = encoder.default(http_server_request)
        print(f"value: {value!r}")
        # Check the query values for expected values
        self.assertIsInstance(value, dict)

    @pytest.mark.skip(reason="Not implemented yet")
    def test_tornado_web_StaticFileHandler(self):
        raise NotImplementedError("...work to do!")
