#!/usr/bin/env python3
"""
Entry point for the TradingView to Telegram Alert Server
"""
import sys
from app import create_app
from config import config


def main():
    """Main entry point"""

    # Create app
    try:
        app = create_app()
    except ValueError as e:
        print(f"❌ Configuration Error: {e}")
        sys.exit(1)

    # Print startup info
    print("\n" + "=" * 50)
    print("TradingView to Telegram Alert Server")
    print("=" * 50)
    print(f"Environment: {config.ENVIRONMENT}")
    print(f"Telegram Bot Token: {'✅ Set' if config.TELEGRAM_BOT_TOKEN else '❌ Not set'}")
    print(f"Telegram Chat ID: {'✅ Set' if config.TELEGRAM_CHAT_ID else '❌ Not set'}")
    print(f"Webhook Secret: {'✅ Set' if config.WEBHOOK_SECRET else '⚠️  Not set (recommended)'}")
    print("=" * 50)
    print("\nEndpoints:")
    print("  GET  /         - Health check")
    print("  POST /webhook  - TradingView webhook receiver")
    print("  GET  /test     - Send test message to Telegram")
    print("=" * 50 + "\n")

    if config.is_production:
        print("⚠️  Running in PRODUCTION mode")
        print("💡 Use gunicorn for production: gunicorn -w 4 -b 0.0.0.0:8080 'app:create_app()'")
        print()

    # Run server
    # NOTE: For production, use gunicorn instead of Flask's dev server
    app.run(
        host=config.HOST,
        port=config.PORT,
        debug=config.is_development  # Only enable debug in development
    )


if __name__ == "__main__":
    main()
