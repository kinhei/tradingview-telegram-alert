"""
Configuration management for the application
"""
import os
import secrets
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Base configuration"""

    # Flask
    SECRET_KEY = os.getenv("SECRET_KEY", secrets.token_hex(32))

    # Telegram
    TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
    TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

    # Webhook Security
    WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")

    # Server
    PORT = int(os.getenv("PORT", 8080))
    HOST = os.getenv("HOST", "0.0.0.0")

    # Environment
    ENVIRONMENT = os.getenv("ENVIRONMENT", "development")

    @property
    def is_production(self):
        return self.ENVIRONMENT == "production"

    @property
    def is_development(self):
        return self.ENVIRONMENT == "development"

    def validate(self):
        """Validate required configuration"""
        errors = []

        if not self.TELEGRAM_BOT_TOKEN:
            errors.append("TELEGRAM_BOT_TOKEN is required")

        if not self.TELEGRAM_CHAT_ID:
            errors.append("TELEGRAM_CHAT_ID is required")

        if self.is_production and not self.WEBHOOK_SECRET:
            errors.append("WEBHOOK_SECRET is required in production")

        return errors


# Create global config instance
config = Config()
