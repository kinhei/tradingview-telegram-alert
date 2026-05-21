"""
Tests for Telegram service
"""
import pytest
from unittest.mock import Mock
from app.services import TelegramService


def test_telegram_service_initialization(telegram_service):
    """Test TelegramService initialization"""
    assert telegram_service.bot_token == "test_token_123"
    assert telegram_service.chat_id == "12345"
    assert "test_token_123" in telegram_service.base_url


def test_send_message_success(telegram_service, mock_requests_post):
    """Test successful message sending"""
    result = telegram_service.send_message("Test message")

    assert result is True
    mock_requests_post.assert_called_once()

    # Verify payload
    call_kwargs = mock_requests_post.call_args[1]
    assert call_kwargs["json"]["text"] == "Test message"
    assert call_kwargs["json"]["parse_mode"] == "HTML"


def test_send_message_failure(telegram_service, mock_requests_post):
    """Test failed message sending"""
    mock_requests_post.side_effect = Exception("Network error")

    result = telegram_service.send_message("Test message")

    assert result is False


def test_format_alert_message(telegram_service):
    """Test alert message formatting"""
    data = {
        "ticker": "AAPL",
        "price": "150.25",
        "exchange": "NASDAQ",
        "interval": "1H",
        "message": "Buy signal"
    }

    message = telegram_service.format_alert_message(data)

    assert "AAPL" in message
    assert "150.25" in message
    assert "NASDAQ" in message
    assert "1H" in message
    assert "Buy signal" in message
    assert "UTC" in message


def test_format_alert_with_missing_fields(telegram_service):
    """Test formatting with missing fields"""
    data = {"message": "Simple alert"}

    message = telegram_service.format_alert_message(data)

    assert "Simple alert" in message
    assert "N/A" in message  # Default for missing fields


def test_format_alert_with_empty_data(telegram_service):
    """Test formatting with empty data"""
    data = {}

    message = telegram_service.format_alert_message(data)

    assert "N/A" in message
    assert "UTC" in message
