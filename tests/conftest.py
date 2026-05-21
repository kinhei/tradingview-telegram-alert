"""
Pytest configuration and fixtures
"""
import os
import pytest
from unittest.mock import Mock, patch

# Set test environment
os.environ["TELEGRAM_BOT_TOKEN"] = "test_token_123"
os.environ["TELEGRAM_CHAT_ID"] = "12345"
os.environ["WEBHOOK_SECRET"] = "test_secret"
os.environ["ENVIRONMENT"] = "development"

from app import create_app
from app.services import TelegramService


@pytest.fixture
def app():
    """Create test Flask app"""
    app = create_app()
    app.config["TESTING"] = True
    return app


@pytest.fixture
def client(app):
    """Create test client"""
    return app.test_client()


@pytest.fixture
def telegram_service():
    """Create TelegramService instance"""
    return TelegramService(
        bot_token="test_token_123",
        chat_id="12345"
    )


@pytest.fixture
def mock_requests_post():
    """Mock requests.post for testing"""
    with patch("requests.post") as mock_post:
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"ok": True}
        mock_post.return_value = mock_response
        yield mock_post
