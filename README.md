# TradingView to Telegram Alert System

A Flask-based webhook service that receives TradingView alerts and forwards them to Telegram. The project is designed to run locally during development and continuously on a Linux cloud server using Docker.

## Highlights

- TradingView webhook endpoint with optional shared-secret authentication
- Telegram Bot API integration with HTML-formatted alert messages
- Health check and local test endpoints
- Docker and Docker Compose deployment support
- Environment-based configuration through `.env`
- Unit tests for routing, validation, and Telegram message formatting
- Cloud-server friendly scripts for deployment checks and heartbeat monitoring

## Architecture

```text
TradingView Alert
      |
      v
Flask Webhook API
      |
      v
TelegramService
      |
      v
Telegram Bot API
      |
      v
Telegram Chat / Channel
```

## Tech Stack

- Python
- Flask
- Requests
- Docker
- Gunicorn
- Docker Compose
- Pytest
- Telegram Bot API

## Local Setup

Create a virtual environment and install dependencies:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create your local environment file:

```bash
cp .env.example .env
```

Then add your own values:

```text
TELEGRAM_BOT_TOKEN=your_bot_token_here
TELEGRAM_CHAT_ID=your_chat_id_here
WEBHOOK_SECRET=your_webhook_secret_here
PORT=8080
ENVIRONMENT=development
```

Run the app locally:

```bash
python run.py
```

Health check:

```bash
curl http://localhost:8080/
```

Send a local Telegram test message:

```bash
python scripts/test_telegram.py
```

## TradingView Webhook

Use this URL format in TradingView:

```text
https://your-domain.example/webhook?secret=YOUR_WEBHOOK_SECRET
```

Example alert body:

```json
{
  "ticker": "{{ticker}}",
  "price": "{{close}}",
  "exchange": "{{exchange}}",
  "interval": "{{interval}}",
  "message": "{{ticker}} crossed {{close}}"
}
```

The service also accepts plain text webhook bodies for simple alert messages.

## API Endpoints

### `GET /`

Returns service status and environment metadata.

### `POST /webhook`

Receives TradingView alert payloads and forwards formatted messages to Telegram.

Authentication can be provided through either:

- `?secret=YOUR_WEBHOOK_SECRET`
- `X-Webhook-Secret: YOUR_WEBHOOK_SECRET`

### `GET /test`

Sends a formatted system-alive message to Telegram. This is useful for verifying that the server can reach Telegram after deployment.

## Deployment Notes

This project can be deployed on any Linux cloud VM or container host. A typical production setup is:

1. Provision a cloud VM.
2. SSH into the server.
3. Clone the repository.
4. Create a server-side `.env` file with your own credentials.
5. Start the app with Docker Compose.
6. Put a reverse proxy such as NGINX or Caddy in front of the app.
7. Enable HTTPS.
8. Configure TradingView to call the public webhook URL.

The repository intentionally does not include provider-specific deployment instructions or private server details. Use the cloud provider, SSH workflow, domain, and reverse-proxy setup that fit your own environment.

## Docker

Build and start the service:

```bash
docker-compose build
docker-compose up -d
```

Check logs:

```bash
docker-compose logs -f
```

Stop the service:

```bash
docker-compose down
```

## Security Practices

- Do not commit `.env` or real credentials.
- Use a strong random `WEBHOOK_SECRET`.
- Use HTTPS for public webhook URLs.
- Regenerate Telegram tokens if they are ever exposed.
- Keep cloud firewall rules limited to the ports you actually need.
- Store production secrets on the server or in your deployment platform's secret manager.

## Project Structure

```text
tradingview_telegram_alert/
├── app/
│   ├── __init__.py
│   ├── routes.py
│   ├── services.py
│   └── utils.py
├── scripts/
│   ├── heartbeat.sh
│   ├── test_telegram.py
│   └── test_webhook.py
├── tests/
├── config.py
├── docker-compose.yml
├── Dockerfile
├── gunicorn_config.py
├── requirements.txt
└── run.py
```

## Testing

Install development dependencies:

```bash
pip install -r requirements-dev.txt
```

Run tests:

```bash
pytest
```
