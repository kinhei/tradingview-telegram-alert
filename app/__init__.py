"""
Flask application factory
"""
import logging
from flask import Flask

from config import config
from app.services import TelegramService
from app.routes import api, init_routes


def create_app():
    """
    Create and configure the Flask application.

    Returns:
        Configured Flask app
    """
    # Validate configuration
    errors = config.validate()
    if errors:
        for error in errors:
            logging.error(f"Configuration error: {error}")
        if config.is_production:
            raise ValueError("Invalid configuration for production")

    # Create Flask app
    app = Flask(__name__)
    app.config.from_object(config)

    # Configure logging
    logging.basicConfig(
        level=logging.INFO if config.is_production else logging.DEBUG,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    # Create Telegram service
    telegram_service = TelegramService(
        bot_token=config.TELEGRAM_BOT_TOKEN,
        chat_id=config.TELEGRAM_CHAT_ID
    )

    # Initialize routes with service
    init_routes(telegram_service)

    # Register blueprints
    app.register_blueprint(api)

    return app
