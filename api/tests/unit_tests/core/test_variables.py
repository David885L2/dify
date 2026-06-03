import sys
from unittest.mock import MagicMock

# Mock deep dependency chain before importing
for mod_name in ["redis", "extensions.ext_redis", "gmpy2", "libs.gmpy2_pkcs10aep_cipher"]:
    sys.modules.setdefault(mod_name, MagicMock())

import pytest

from core.variables.exc import VariableError
from core.variables.segment_group import SegmentGroup
from core.variables.segments import (
    ArrayAnySegment,
    ArrayNumberSegment,
    ArrayObjectSegment,
    ArrayStringSegment,
    FloatSegment,
    IntegerSegment,
    NoneSegment,
    ObjectSegment,
    StringSegment,
)
from core.variables.types import SegmentType
from core.variables.variables import (
    ArrayAnyVariable,
    ArrayNumberVariable,
    ArrayObjectVariable,
    ArrayStringVariable,
    FloatVariable,
    IntegerVariable,
    NoneVariable,
    ObjectVariable,
    SecretVariable,
    StringVariable,
)


class TestSegmentTypes:
    def test_string_segment(self):
        seg = StringSegment(value="hello")
        assert seg.value == "hello"
        assert seg.value_type == SegmentType.STRING
        assert seg.text == "hello"
        assert seg.log == "hello"
        assert seg.markdown == "hello"

    def test_float_segment(self):
        seg = FloatSegment(value=3.14)
        assert seg.value == 3.14
        assert seg.value_type == SegmentType.NUMBER
        assert seg.text == "3.14"

    def test_integer_segment(self):
        seg = IntegerSegment(value=42)
        assert seg.value == 42
        assert seg.value_type == SegmentType.NUMBER
        assert seg.text == "42"

    def test_none_segment(self):
        seg = NoneSegment()
        assert seg.value is None
        assert seg.value_type == SegmentType.NONE
        assert seg.text == ""
        assert seg.log == ""
        assert seg.markdown == ""

    def test_object_segment(self):
        seg = ObjectSegment(value={"key": "val"})
        assert seg.value_type == SegmentType.OBJECT
        assert '"key"' in seg.text
        assert '"val"' in seg.text

    def test_array_string_segment(self):
        seg = ArrayStringSegment(value=["a", "b"])
        assert seg.value_type == SegmentType.ARRAY_STRING
        assert seg.text == '["a", "b"]'

    def test_array_number_segment(self):
        seg = ArrayNumberSegment(value=[1, 2.5])
        assert seg.value_type == SegmentType.ARRAY_NUMBER

    def test_array_any_segment(self):
        seg = ArrayAnySegment(value=[1, "two", None])
        assert seg.value_type == SegmentType.ARRAY_ANY

    def test_array_object_segment(self):
        seg = ArrayObjectSegment(value=[{"a": 1}])
        assert seg.value_type == SegmentType.ARRAY_OBJECT

    def test_segment_to_object(self):
        seg = StringSegment(value="test")
        assert seg.to_object() == "test"

    def test_segment_size(self):
        seg = StringSegment(value="test")
        assert seg.size > 0

    def test_segment_frozen(self):
        seg = StringSegment(value="test")
        with pytest.raises((AttributeError, TypeError, ValueError)):
            seg.value = "changed"

    def test_value_type_validation(self):
        with pytest.raises((ValueError, TypeError)):
            StringSegment(value="hello", value_type=SegmentType.NUMBER)


class TestSegmentGroup:
    def test_group_text(self):
        segments = [StringSegment(value="hello"), StringSegment(value=" world")]
        group = SegmentGroup(value=segments)
        assert group.text == "hello world"
        assert group.value_type == SegmentType.GROUP

    def test_group_log(self):
        segments = [StringSegment(value="a"), StringSegment(value="b")]
        group = SegmentGroup(value=segments)
        assert group.log == "ab"

    def test_group_markdown(self):
        segments = [StringSegment(value="x"), StringSegment(value="y")]
        group = SegmentGroup(value=segments)
        assert group.markdown == "xy"

    def test_group_to_object(self):
        segments = [StringSegment(value="a"), IntegerSegment(value=1)]
        group = SegmentGroup(value=segments)
        assert group.to_object() == ["a", 1]

    def test_empty_group(self):
        group = SegmentGroup(value=[])
        assert group.text == ""
        assert group.to_object() == []


class TestVariables:
    def test_string_variable(self):
        var = StringVariable(name="test_var", value="hello")
        assert var.name == "test_var"
        assert var.value == "hello"
        assert var.value_type == SegmentType.STRING
        assert var.id  # should have auto-generated UUID

    def test_float_variable(self):
        var = FloatVariable(name="pi", value=3.14)
        assert var.name == "pi"
        assert var.value == 3.14

    def test_integer_variable(self):
        var = IntegerVariable(name="count", value=10)
        assert var.value == 10

    def test_object_variable(self):
        var = ObjectVariable(name="data", value={"key": "val"})
        assert var.value == {"key": "val"}

    def test_array_string_variable(self):
        var = ArrayStringVariable(name="tags", value=["a", "b"])
        assert var.value == ["a", "b"]

    def test_array_number_variable(self):
        var = ArrayNumberVariable(name="nums", value=[1, 2])
        assert list(var.value) == [1, 2]

    def test_array_object_variable(self):
        var = ArrayObjectVariable(name="items", value=[{"x": 1}])
        assert var.value == [{"x": 1}]

    def test_array_any_variable(self):
        var = ArrayAnyVariable(name="mixed", value=[1, "two"])
        assert list(var.value) == [1, "two"]

    def test_none_variable(self):
        var = NoneVariable(name="empty")
        assert var.value is None
        assert var.value_type == SegmentType.NONE

    def test_secret_variable_log_is_obfuscated(self):
        var = SecretVariable(name="token", value="sk-1234567890abcdef")
        assert "sk-123" in var.log
        assert "*" in var.log
        assert "sk-1234567890abcdef" not in var.log

    def test_secret_variable_short_value(self):
        var = SecretVariable(name="token", value="short")
        assert var.log == "*" * 20

    def test_variable_description_default(self):
        var = StringVariable(name="x", value="v")
        assert var.description == ""

    def test_variable_selector_default(self):
        var = StringVariable(name="x", value="v")
        assert list(var.selector) == []


class TestSegmentTypeEnum:
    def test_all_types_exist(self):
        assert SegmentType.NUMBER == "number"
        assert SegmentType.STRING == "string"
        assert SegmentType.OBJECT == "object"
        assert SegmentType.SECRET == "secret"
        assert SegmentType.FILE == "file"
        assert SegmentType.ARRAY_ANY == "array[any]"
        assert SegmentType.ARRAY_STRING == "array[string]"
        assert SegmentType.ARRAY_NUMBER == "array[number]"
        assert SegmentType.ARRAY_OBJECT == "array[object]"
        assert SegmentType.ARRAY_FILE == "array[file]"
        assert SegmentType.NONE == "none"
        assert SegmentType.GROUP == "group"


class TestVariableError:
    def test_is_value_error(self):
        err = VariableError("test")
        assert isinstance(err, ValueError)
        assert str(err) == "test"
