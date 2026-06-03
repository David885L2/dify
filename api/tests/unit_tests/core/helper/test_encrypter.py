import sys
from unittest.mock import MagicMock

# Mock the deep dependency chain before importing encrypter
for mod_name in ["redis", "extensions.ext_redis", "gmpy2", "libs.gmpy2_pkcs10aep_cipher"]:
    sys.modules.setdefault(mod_name, MagicMock())

from core.helper.encrypter import obfuscated_token


def test_obfuscated_token_empty_string():
    assert obfuscated_token("") == ""


def test_obfuscated_token_none():
    assert obfuscated_token(None) is None


def test_obfuscated_token_short_string():
    assert obfuscated_token("abc") == "*" * 20
    assert obfuscated_token("12345678") == "*" * 20


def test_obfuscated_token_long_string():
    token = "sk-1234567890abcdef"
    result = obfuscated_token(token)
    assert result.startswith("sk-123")
    assert result.endswith("ef")
    assert "************" in result
    assert len(result) == 6 + 12 + 2


def test_obfuscated_token_exactly_nine_chars():
    token = "123456789"
    result = obfuscated_token(token)
    assert result == "123456" + "************" + "89"
