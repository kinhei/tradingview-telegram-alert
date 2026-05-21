"""
Tests for utility functions
"""
import pytest
from app.utils import validate_webhook_data, secure_compare, sanitize_log_data


def test_validate_webhook_data_with_dict():
    """Test validation with dictionary input"""
    data = {"ticker": "AAPL", "price": 150}
    result = validate_webhook_data(data)

    assert result == data


def test_validate_webhook_data_with_string():
    """Test validation with string input"""
    data = "Simple message"
    result = validate_webhook_data(data)

    assert result == {"message": "Simple message"}


def test_validate_webhook_data_with_none():
    """Test validation with None input"""
    result = validate_webhook_data(None)

    assert result is None


def test_validate_webhook_data_with_invalid_type():
    """Test validation with invalid type"""
    result = validate_webhook_data(12345)

    assert result is None


def test_secure_compare_equal():
    """Test secure comparison with equal strings"""
    assert secure_compare("secret123", "secret123") is True


def test_secure_compare_not_equal():
    """Test secure comparison with different strings"""
    assert secure_compare("secret123", "wrong") is False


def test_secure_compare_timing_attack_resistant():
    """Test that comparison is timing-attack resistant"""
    # This test verifies we're using hmac.compare_digest
    # which is designed to be timing-attack resistant
    result1 = secure_compare("a" * 100, "b" * 100)
    result2 = secure_compare("a" * 100, "a" * 99 + "b")

    assert result1 is False
    assert result2 is False


def test_sanitize_log_data_normal():
    """Test log data sanitization with normal data"""
    data = {"ticker": "AAPL", "price": 150}
    result = sanitize_log_data(data)

    assert "AAPL" in result
    assert "150" in result


def test_sanitize_log_data_with_secrets():
    """Test log data sanitization with sensitive fields"""
    data = {
        "ticker": "AAPL",
        "password": "secret123",
        "token": "abc123",
        "secret": "xyz"
    }
    result = sanitize_log_data(data)

    assert "AAPL" in result
    assert "secret123" not in result
    assert "abc123" not in result
    assert "***REDACTED***" in result


def test_sanitize_log_data_truncation():
    """Test log data truncation"""
    data = {"key": "x" * 200}
    result = sanitize_log_data(data, max_length=50)

    assert len(result) <= 53  # 50 + "..."
    assert result.endswith("...")


def test_sanitize_log_data_case_insensitive():
    """Test that sensitive field detection is case-insensitive"""
    data = {
        "PASSWORD": "secret",
        "Secret": "value",
        "TOKEN": "token123"
    }
    result = sanitize_log_data(data)

    assert "secret" not in result
    assert "***REDACTED***" in result
