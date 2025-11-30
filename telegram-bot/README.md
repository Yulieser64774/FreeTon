Telegram bot project (aiogram) with a simple FastAPI internal API.

Files included:
- bot/: python package with bot code and a FastAPI app (webapi.py)
- .env: example env with BOT_TOKEN (you provided)
- requirements.txt
- Dockerfile, docker-compose.yml

How to run (development):
1. Create a virtualenv and install requirements:
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt

2. Ensure .env is set (BOT_TOKEN is already present).
3. Run the bot (polling) in one terminal:
   python -m bot.main

4. Run the API (FastAPI) in another terminal:
   uvicorn bot.webapi:app --host 0.0.0.0 --port 8000

API:
- Protected by header X-API-KEY (set ADMIN_API_KEY in .env).
- POST /tasks -> create task (admin)
- GET /tasks -> list tasks
- GET /metrics -> basic metrics

Note: This project uses SQLite by default for local testing.
