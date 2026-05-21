"""
Business logic for Telegram messaging
"""
import logging
import requests
from typing import Optional
from datetime import datetime, timezone
import socket

logger = logging.getLogger(__name__)


class TelegramService:
    """Service for sending messages to Telegram"""

    def __init__(self, bot_token: str, chat_id: str):
        self.bot_token = bot_token
        self.chat_id = chat_id
        self.base_url = f"https://api.telegram.org/bot{bot_token}"

    def send_message(self, message: str, parse_mode: str = "HTML") -> bool:
        """
        Send a message to Telegram.

        Args:
            message: The message text to send
            parse_mode: "HTML" or "Markdown"

        Returns:
            True if successful, False otherwise
        """
        url = f"{self.base_url}/sendMessage"

        payload = {
            "chat_id": self.chat_id,
            "text": message,
            "parse_mode": parse_mode
        }

        try:
            response = requests.post(url, json=payload, timeout=10)
            response.raise_for_status()
            logger.info("Telegram message sent successfully")
            return True
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to send Telegram message: {e}")
            return False

    def format_alert_message(self, data: dict) -> str:
        """
        Format alert data into a nice Telegram message.

        Args:
            data: Dictionary containing alert information

        Returns:
            Formatted HTML message
        """
        timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")

        # Extract fields
        ticker = data.get("ticker", "N/A")
        price = data.get("price", "N/A")
        exchange = data.get("exchange", "N/A")
        interval = data.get("interval", "N/A")
        msg_content = data.get("message", "")

        # Build message
        lines = [
            f"🚀 <b>TradingView Signal: {ticker}</b>",
            f"━━━━━━━━━━━━━━━━━━",
            f"🏛 <b>Exchange:</b> <code>{exchange}</code>",
            f"💰 <b>Price:</b> <code>${price}</code>",
            f"⏱ <b>Timeframe:</b> {interval}",
            f"📝 <b>Note:</b> {msg_content}",
            f"━━━━━━━━━━━━━━━━━━",
            f"⏰ <i>{timestamp} (UTC)</i>",
        ]

        return "\n".join(lines)

    def format_system_alive_message(self, host: Optional[str] = None) -> str:
        """
        Format a system heartbeat message for Telegram.

        Args:
            host: Optional hostname override for tests or custom deployments

        Returns:
            Formatted HTML message
        """
        timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
        host_name = host or socket.gethostname()

        lines = [
            "✅ <b>System Alive &amp; Running</b>",
            "━━━━━━━━━━━━━━━━━━",
            f"🕒 <b>Time:</b> <code>{timestamp}</code>",
            f"🖥 <b>Host:</b> <code>{host_name}</code>",
        ]

        return "\n".join(lines)
