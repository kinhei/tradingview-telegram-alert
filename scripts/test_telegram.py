#!/usr/bin/env python3
"""
Quick test script to verify Telegram credentials and connection
"""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR))

from app.services import TelegramService

load_dotenv()

token = os.getenv("TELEGRAM_BOT_TOKEN")
chat_id = os.getenv("TELEGRAM_CHAT_ID")

if token and chat_id:
    telegram_service = TelegramService(token, chat_id)
    message = telegram_service.format_system_alive_message()

    if telegram_service.send_message(message):
        print("✅ SUCCESS: Test message sent to Telegram!")
    else:
        print("❌ ERROR: Failed to send test message to Telegram")
else:
    print("❌ ERROR: TELEGRAM_BOT_TOKEN or TELEGRAM_CHAT_ID not set in .env file")
