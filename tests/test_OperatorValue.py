import sys
import unittest

from datetime import datetime
from pathlib import Path

# https://pymongo.readthedocs.io/en/stable/
from bson.objectid import ObjectId
from bson.errors import InvalidId

import pytest

# Make sure the project root and src are part of the system import path
sys.path.append(f"{Path(__file__).resolve().parent.parent}")
sys.path.append(f"{Path(__file__).resolve().parent.parent}/src")

from src.mongo_operator import operator_value


# https://docs.python.org/3/library/unittest.html#unittest.TestCase
class TestOperatorValue(unittest.TestCase):
    def test_objectid(self):
        field, value = operator_value("_id", "abcdef0123456789abcdef01")
        print(f"field: {field!r}, value: {value!r}")
        # Check the query values for expected values
        self.assertEqual(field, "_id")
        self.assertIsInstance(value, ObjectId)

    def test_objectid_none(self):
        field, value = operator_value("_id", None)
        print(f"field: {field!r}, value: {value!r}")
        # Check the query values for expected values
        self.assertEqual(field, "_id")
        self.assertIsNone(value)

    def test_objectid_error(self):
        # https://pymongo.readthedocs.io/en/stable/api/bson/errors.html#bson.errors.InvalidId
        with pytest.raises(InvalidId):
            field, value = operator_value("_id", "an invalid _id")
            print(f"{field!r}: {value!r}")

    def test_bool_true(self):
        field, value = operator_value("field", "true")
        print(f"field: {field!r}, value: {value!r}")
        # Check the query values for expected values
        self.assertEqual(field, "field")
        self.assertEqual(value, True)

    def test_bool_false(self):
        field, value = operator_value("field", "false")
        print(f"field: {field!r}, value: {value!r}")
        # Check the query values for expected values
        self.assertEqual(field, "field")
        self.assertEqual(value, False)

    def test_int(self):
        field, value = operator_value("field", "1234")
        print(f"field: {field!r}, value: {value!r}")
        # Check the query values for expected values
        self.assertEqual(field, "field")
        self.assertEqual(value, 1234)

    def test_nonetype(self):
        field, value = operator_value("field", "$none")
        print(f"field: {field!r}, value: {value!r}")
        # Check the query values for expected values
        self.assertEqual(field, "field")
        self.assertIsNone(value)

    def test_float(self):
        field, value = operator_value("field", "12.34")
        print(f"field: {field!r}, value: {value!r}")
        # Check the query values for expected values
        self.assertEqual(field, "field")
        self.assertEqual(value, 12.34)

    def test_not_a_str(self):
        field, value = operator_value("field", None)
        print(f"field: {field!r}, value: {value!r}")
        # Check the query values for expected values
        self.assertEqual(field, "field")
        self.assertEqual(value, None)

    def test_datetime(self):
        field, value = operator_value("field", "2025-09-13T13:42:24")
        print(f"field: {field!r}, value: {value!r}")
        # Check the query values for expected values
        self.assertEqual(field, "field")
        self.assertEqual(value, datetime(2025, 9, 13, 13, 42, 24))

    def test_not_an_operator(self):
        field, value = operator_value("field", "value")
        print(f"field: {field!r}, value: {value!r}")
        # Check the query values for expected values
        self.assertEqual(field, "field")
        self.assertEqual(value, "value")

    def test_unknown_operator(self):
        field, value = operator_value("field", "$unknown:value")
        print(f"field: {field!r}, value: {value!r}")
        # Check the query values for expected values
        self.assertEqual(field, "field")
        self.assertEqual(value, "value")

    def test_value_as_list(self):
        field, value = operator_value("field", "$list:a,b,c")
        print(f"field: {field!r}, value: {value!r}")
        # Check the query values for expected values
        self.assertEqual(field, "field")
        self.assertEqual(value, ["a", "b", "c"])

    def test_nested_field(self):
        field, value = operator_value("$nested:some.field", "true")
        print(f"field: {field!r}, value: {value!r}")
        # Check the query values for expected values
        self.assertEqual(field, "some")
        self.assertEqual(value, {"field": True})

    def test_datetime_now(self):
        field, value = operator_value("field", "$test:$now")
        print(f"field: {field!r}, value: {value!r}")
        # Check the query values for expected values
        self.assertEqual(field, "field")
        self.assertIsInstance(value, datetime)

    def test_operator_between(self):
        field, value = operator_value(
            "field", "$between:2025-08-01T00:00,2025-08-31T23:59"
        )
        print(f"field: {field!r}, value: {value!r}")
        # Check the query values for expected values
        self.assertEqual(field, "field")
        self.assertIsInstance(value, dict)
        self.assertIsInstance(value["$gte"], datetime)
        self.assertIsInstance(value["$lte"], datetime)

    def test_array_operator_all(self):
        field, value = operator_value("field", "$all:a,b,c")
        print(f"field: {field!r}, value: {value!r}")
        self.assertEqual(field, "field")
        self.assertEqual(value, {"$all": ["a", "b", "c"]})

    def test_comparison_operators(self):
        for operator in [
            "$lte",
            "$eq",
            "$gt",
            "$gte",
            "$lt",
            "$lte",
            "$ne",
        ]:
            field, value = operator_value("field", f"{operator}:value")
            print(f"field: {field!r}, value: {value!r}")
            self.assertEqual(field, "field")
            self.assertEqual(value, {operator: "value"})

    def test_logical_operators(self):
        for operator in [
            "$and",
            "$only",
            "$nor",
            "$or",
            "$any",
        ]:
            field, value = operator_value("field", f"{operator}:value")
            print(f"field: {field!r}, value: {value!r}")
            if operator == "$only":
                self.assertEqual(field, "$and")
            elif operator == "$any":
                self.assertEqual(field, "$or")
            else:
                self.assertEqual(field, operator)
            self.assertEqual(value, [{"field": "value"}])

    def test_logical_operator_not(self):
        field, value = operator_value("field", "$not:operator:expression")
        print(f"field: {field!r}, value: {value!r}")
        self.assertEqual(field, "field")
        self.assertEqual(value, {"$not": {"operator": "expression"}})

    def test_logical_operator_in_nin(self):
        for operator in [
            "$in",
            "$nin",
        ]:
            field, value = operator_value("field", f"{operator}:value")
            print(f"field: {field!r}, value: {value!r}")
            self.assertEqual(field, "field")
            self.assertEqual(value, {operator: ["value"]})

    def test_logical_operator_both_in_and_nin(self):
        field, value = operator_value("field", "$in:a,b;$nin:c,d")
        print(f"field: {field!r}, value: {value!r}")
        self.assertEqual(field, "field")
        self.assertEqual(value, {"$in": ["a", "b"], "$nin": ["c", "d"]})

    def test_element_operator_exists(self):
        field, value = operator_value("field", "$exists:value")
        print(f"field: {field!r}, value: {value!r}")
        self.assertEqual(field, "field")
        self.assertEqual(value, {"$exists": "value"})

    def test_evaluation_operator_regex(self):
        field, value = operator_value("field", "$regex:value")
        print(f"field: {field!r}, value: {value!r}")
        self.assertEqual(field, "field")
        self.assertEqual(value, {"$regex": "value", "$options": "i"})

    def test_evaluation_operator_text(self):
        for operator in [
            "$text",
            "$search",
        ]:
            field, value = operator_value("field", f"{operator}:some+value")
            print(f"field: {field!r}, value: {value!r}")
            self.assertEqual(field, "$text")
            self.assertEqual(value, {"$search": "some value"})
