# EasyTrip Telegram Bot (Mini App entrypoint)

This version keeps the Telegram bot as a lightweight entrypoint to the EasyTrip Mini App.

## Files
- `bot.py` — `/start`, `/app`, and `/help` commands; no legacy questionnaire.
- `config.py` — reads `BOT_TOKEN` and `MINI_APP_URL` from environment variables / `.env`.
- `requirements.txt` — runtime dependencies for this bot only.

## Environment
Set these variables in the deployment environment or in a local `.env` file:
- `BOT_TOKEN` — Telegram bot token (required).
- `MINI_APP_URL` — HTTPS URL of the deployed Mini App (recommended).

`TRAVELPAYOUTS_TOKEN` and `TRAVELPAYOUTS_MARKER` are optional in this bot-only runtime.
Do not commit `.env` or share it publicly.

## Run
```bash
pip install -r requirements.txt
python bot.py
```

The Telegram Menu Button URL is configured separately in BotFather. Set it to the same HTTPS `MINI_APP_URL`.
