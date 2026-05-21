#!/usr/bin/env python3
"""
Test the webhook endpoint with sample TradingView data
"""

import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get webhook secret
webhook_secret = os.getenv("WEBHOOK_SECRET")

# Test data that mimics TradingView webhook payload
test_data = {
    "ticker": "SPX",
    "exchange": "NASDAQ",
    "price": "7000.50",
    "interval": "1D",
    "action": "BUY",
    "message": "S&P 500 has reached 7000! 🎯",
}

# Prepare headers with webhook secret
headers = {}
if webhook_secret:
    headers["X-Webhook-Secret"] = webhook_secret
    print("✓ Using webhook secret from .env")
else:
    print("⚠️  Warning: No WEBHOOK_SECRET found in .env file")

# Test with JSON payload
print("\nTesting webhook with JSON payload...")
response = requests.post(
    "http://localhost:8080/webhook",
    json=test_data,
    headers=headers,
    timeout=10
)

print(f"Status Code: {response.status_code}")
print(f"Response: {response.json()}")

# Test with plain text payload
print("\n\nTesting webhook with plain text payload...")
plain_text_headers = {**headers, "Content-Type": "text/plain"}
response2 = requests.post(
    "http://localhost:8080/webhook",
    data="🚨 Alert: AAPL price is now 150.25",
    headers=plain_text_headers,
    timeout=10,
)

print(f"Status Code: {response2.status_code}")
print(f"Response: {response2.json()}")
