"""
Flask routes for the webhook server
"""
import logging
from datetime import datetime
from flask import Blueprint, request, jsonify

from app.utils import validate_webhook_data, secure_compare, sanitize_log_data
from config import config

logger = logging.getLogger(__name__)

# Create blueprint
api = Blueprint('api', __name__)

# Will be injected by app factory
telegram_service = None


def init_routes(telegram_svc):
    """Initialize routes with telegram service"""
    global telegram_service
    telegram_service = telegram_svc


@api.route("/", methods=["GET"])
def home():
    """Health check endpoint"""
    return jsonify({
        "status": "running",
        "service": "TradingView to Telegram Alert",
        "timestamp": datetime.now().isoformat(),
        "environment": config.ENVIRONMENT
    })


@api.route("/webhook", methods=["POST"])
def webhook():
    """
    Webhook endpoint for TradingView alerts.

    Security:
    - Requires X-Webhook-Secret header if WEBHOOK_SECRET is configured
    - Validates and sanitizes input data
    - Logs are sanitized to avoid exposing sensitive data
    """
    try:
        # Verify webhook secret if configured
        if config.WEBHOOK_SECRET:
            # Check URL query parameter first (for TradingView compatibility)
            provided_secret = request.args.get("secret", "")
            # Fall back to header (for backward compatibility)
            if not provided_secret:
                provided_secret = request.headers.get("X-Webhook-Secret", "")

            if not secure_compare(provided_secret, config.WEBHOOK_SECRET):
                logger.warning("Invalid webhook secret received")
                return jsonify({"error": "Unauthorized"}), 401

        # Get and validate payload
        if request.is_json:
            data = request.get_json()
        else:
            # TradingView might send plain text
            data = request.data.decode("utf-8")
            if not data:
                data = {"message": "Alert triggered (no message content)"}

        # Validate data
        validated_data = validate_webhook_data(data)
        if validated_data is None:
            logger.warning("Invalid webhook data format")
            return jsonify({"error": "Invalid data format"}), 400

        # Log sanitized data
        logger.info(f"Received webhook: {sanitize_log_data(validated_data)}")

        # Format and send message
        message = telegram_service.format_alert_message(validated_data)
        success = telegram_service.send_message(message)

        if success:
            return jsonify({
                "status": "success",
                "message": "Alert sent to Telegram"
            }), 200
        else:
            return jsonify({
                "status": "error",
                "message": "Failed to send to Telegram"
            }), 500

    except Exception as e:
        logger.error(f"Webhook error: {e}", exc_info=True)
        return jsonify({"error": "Internal server error"}), 500


@api.route("/test", methods=["GET", "POST"])
def test_alert():
    """Test endpoint to verify Telegram integration"""
    test_message = telegram_service.format_system_alive_message()

    success = telegram_service.send_message(test_message)

    if success:
        return jsonify({
            "status": "success",
            "message": "Test message sent to Telegram"
        }), 200
    else:
        return jsonify({
            "status": "error",
            "message": "Failed to send test message"
        }), 500
