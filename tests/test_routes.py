"""
Tests for Flask routes
"""
import json
import pytest
from unittest.mock import patch


def test_home_endpoint(client):
    """Test the home/health check endpoint"""
    response = client.get("/")
    assert response.status_code == 200

    data = response.get_json()
    assert data["status"] == "running"
    assert "timestamp" in data


def test_webhook_without_secret(client, mock_requests_post):
    """Test webhook endpoint without secret (development mode)"""
    payload = {
        "ticker": "AAPL",
        "price": "150.25",
        "exchange": "NASDAQ",
        "interval": "1H",
        "message": "Buy signal"
    }

    with patch("config.config.WEBHOOK_SECRET", None):
        response = client.post(
            "/webhook",
            json=payload,
            content_type="application/json"
        )

    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "success"


def test_webhook_with_valid_secret(client, mock_requests_post):
    """Test webhook endpoint with valid secret"""
    payload = {
        "ticker": "AAPL",
        "price": "150.25",
        "exchange": "NASDAQ",
        "interval": "1H",
        "message": "Buy signal"
    }

    response = client.post(
        "/webhook",
        json=payload,
        headers={"X-Webhook-Secret": "test_secret"},
        content_type="application/json"
    )

    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "success"


def test_webhook_with_invalid_secret(client):
    """Test webhook endpoint with invalid secret"""
    payload = {
        "ticker": "AAPL",
        "price": "150.25"
    }

    response = client.post(
        "/webhook",
        json=payload,
        headers={"X-Webhook-Secret": "wrong_secret"},
        content_type="application/json"
    )

    assert response.status_code == 401
    data = response.get_json()
    assert "error" in data


def test_webhook_with_plain_text(client, mock_requests_post):
    """Test webhook endpoint with plain text payload"""
    with patch("config.config.WEBHOOK_SECRET", None):
        response = client.post(
            "/webhook",
            data="Alert: Price reached target",
            content_type="text/plain"
        )

    assert response.status_code == 200


def test_webhook_with_empty_payload(client, mock_requests_post):
    """Test webhook endpoint with empty payload"""
    with patch("config.config.WEBHOOK_SECRET", None):
        response = client.post("/webhook")

    assert response.status_code == 200


def test_test_endpoint(client, mock_requests_post):
    """Test the /test endpoint"""
    response = client.get("/test")

    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "success"

    # Verify Telegram API was called
    mock_requests_post.assert_called_once()


def test_test_endpoint_sends_system_alive_message(client, mock_requests_post):
    """Test that /test sends the standard system alive message."""
    response = client.get("/test")

    assert response.status_code == 200
    payload = mock_requests_post.call_args[1]["json"]
    assert "System Alive" in payload["text"]
    assert "Test Alert" not in payload["text"]
    assert "Time:" in payload["text"]
    assert "Host:" in payload["text"]
    assert payload["parse_mode"] == "HTML"


def test_telegram_failure(client):
    """Test webhook when Telegram API fails"""
    with patch("config.config.WEBHOOK_SECRET", None):
        with patch("requests.post") as mock_post:
            mock_post.side_effect = Exception("Network error")

            response = client.post(
                "/webhook",
                json={"message": "test"}
            )

            assert response.status_code == 500
            data = response.get_json()
            assert data["status"] == "error"
