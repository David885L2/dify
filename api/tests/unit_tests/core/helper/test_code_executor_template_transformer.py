import json
from base64 import b64decode
from collections.abc import Mapping

import pytest

from core.helper.code_executor.template_transformer import TemplateTransformer


class ConcreteTransformer(TemplateTransformer):
    """Concrete implementation for testing the abstract base class."""

    @classmethod
    def get_runner_script(cls) -> str:
        return f"run({cls._code_placeholder}, {cls._inputs_placeholder})"


class TestSerializeInputs:
    def test_basic_dict(self):
        inputs = {"key": "value", "num": 42}
        result = ConcreteTransformer.serialize_inputs(inputs)
        decoded = json.loads(b64decode(result).decode("utf-8"))
        assert decoded == inputs

    def test_empty_dict(self):
        result = ConcreteTransformer.serialize_inputs({})
        decoded = json.loads(b64decode(result).decode("utf-8"))
        assert decoded == {}

    def test_unicode(self):
        inputs = {"greeting": "こんにちは"}
        result = ConcreteTransformer.serialize_inputs(inputs)
        decoded = json.loads(b64decode(result).decode("utf-8"))
        assert decoded == inputs


class TestAssembleRunnerScript:
    def test_replaces_placeholders(self):
        code = "def main(): pass"
        inputs = {"x": 1}
        script = ConcreteTransformer.assemble_runner_script(code, inputs)
        assert "def main(): pass" in script
        assert "{{code}}" not in script
        assert "{{inputs}}" not in script

    def test_inputs_are_base64_encoded(self):
        code = "pass"
        inputs = {"key": "value"}
        script = ConcreteTransformer.assemble_runner_script(code, inputs)
        encoded = ConcreteTransformer.serialize_inputs(inputs)
        assert encoded in script


class TestTransformCaller:
    def test_returns_runner_and_preload(self):
        runner, preload = ConcreteTransformer.transform_caller("code", {"a": 1})
        assert "code" in runner
        assert isinstance(preload, str)


class TestGetPreloadScript:
    def test_default_is_empty(self):
        assert ConcreteTransformer.get_preload_script() == ""


class TestExtractResultStr:
    def test_valid_response(self):
        response = 'some output <<RESULT>>{"key": "value"}<<RESULT>> trailing'
        result = ConcreteTransformer.extract_result_str_from_response(response)
        assert result == '{"key": "value"}'

    def test_no_result_tag(self):
        with pytest.raises(ValueError, match="Failed to parse result"):
            ConcreteTransformer.extract_result_str_from_response("no tags here")

    def test_multiline_result(self):
        response = '<<RESULT>>{"a": 1,\n"b": 2}<<RESULT>>'
        result = ConcreteTransformer.extract_result_str_from_response(response)
        assert '"a": 1' in result


class TestTransformResponse:
    def test_valid_json_dict(self):
        response = '<<RESULT>>{"key": "value"}<<RESULT>>'
        result = ConcreteTransformer.transform_response(response)
        assert isinstance(result, Mapping)
        assert result["key"] == "value"

    def test_invalid_json(self):
        response = "<<RESULT>>not-json<<RESULT>>"
        with pytest.raises(ValueError, match="failed to parse response"):
            ConcreteTransformer.transform_response(response)

    def test_non_dict_result(self):
        response = '<<RESULT>>[1, 2, 3]<<RESULT>>'
        with pytest.raises(ValueError, match="result must be a dict"):
            ConcreteTransformer.transform_response(response)

    def test_non_string_keys(self):
        response = '<<RESULT>>{"1": "a"}<<RESULT>>'
        result = ConcreteTransformer.transform_response(response)
        assert result["1"] == "a"
