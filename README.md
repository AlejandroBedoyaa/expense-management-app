# Expense Management Bot

Personal finance manager via Telegram bot + REST API. Send a receipt photo and the bot extracts the data automatically, or log expenses and incomes manually.

- **Telegram bot:** [t.me/DarthBalanceBot](https://t.me/DarthBalanceBot)
- **Dashboard:** In progress

---

## How it works

```
Photo → GPT-4o Vision → Extracted data → Review/Edit → Save to DB
```

You can also manage everything manually through bot commands, and connect an external dashboard via the REST API.

---

## Features

- Receipt scanning via GPT-4o Vision (amount, date, merchant, category)
- Manual expense and income tracking
- Balance and monthly summary
- JWT-authenticated REST API for dashboard integration
- Telegram account linking to web dashboard

---

## Tech Stack

| Layer | Technology |
|---|---|
| Web framework | Flask 3.1 |
| Database | MySQL + SQLAlchemy |
| Bot | python-telegram-bot (async) |
| Vision / OCR | OpenAI GPT-4o mini |
| Auth | Flask-JWT-Extended |
| Migrations | Flask-Migrate / Alembic |

---

## Setup

### Prerequisites

- Python 3.8+
- MySQL database
- Telegram bot token — create one at [@BotFather](https://t.me/BotFather)
- OpenAI API key — get one at [platform.openai.com](https://platform.openai.com)

### 1. Clone and install

```bash
git clone https://github.com/AlejandroBedoyaa/expense-management-app
cd expense-management-app
python -m venv venv

# Linux / Mac
source venv/bin/activate

# Windows (PowerShell)
.\venv\Scripts\activate

pip install -r requirements.txt
```

### 2. Configure environment

Copy the example file and fill in your values:

```bash
cp .env.example .env
```

```env
FLASK_ENV=development
PORT=5000
HOST=127.0.0.1
JWT_SECRET_KEY=your_secret_key

# Logging
LOG_BOT_FILE=logs/bot.log
LOG_BOT_EXTERNAL_LIBS_FILE=logs/external_libs.log

# Uploads
FILE_FOLDER=files/tickets
MAX_CONTENT_LENGTH=16777216

# Database
DATABASE_URL=mysql+pymysql://user:password@localhost:3306/mydb

# Telegram
TELEGRAM_BOT_TOKEN=your_telegram_token
TELEGRAM_BOT_URL=your_telegram_bot_url
TELEGRAM_BOT_NAME=YourBotName

# OpenAI (receipt scanning)
OPENAI_API_KEY=sk-...

# Dashboard
DASHBOARD_URL=http://localhost:5173
TOKEN_EXPIRATION_MINUTES=15
```

### 3. Initialize the database

```bash
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

---

## Running

Open two terminals:

```bash
# Terminal 1 — Flask API
python run.py

# Terminal 2 — Telegram Bot
python bot.py
```

---

## Bot Commands

| Command | Description |
|---|---|
| `/start` | Initialize the bot |
| `/help` | Show available commands |
| Send a photo | Scan a receipt with GPT-4o Vision |
| `/edit <field> <value>` | Edit a field from the last scanned receipt |
| `/save` | Save the extracted expense to the database |
| `/expense` | Log a manual expense |
| `/income` | Log a manual income |
| `/expenses` | List all expenses |
| `/incomes` | List all incomes |
| `/balance` | Show current balance |
| `/summary` | Show monthly financial summary |
| `/link_account` | Generate a token to link your Telegram to the dashboard |
| `/dashboard` | Get the dashboard link |

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/expenses` | List expenses |
| `POST` | `/api/expenses` | Create expense |
| `DELETE` | `/api/expenses/<id>` | Delete expense |
| `GET` | `/api/expenses/monthly` | Monthly expense totals |
| `GET` | `/api/incomes` | List incomes |
| `POST` | `/api/incomes` | Create income |
| `DELETE` | `/api/incomes/<id>` | Delete income |
| `GET` | `/api/balances` | Total balance |
| `GET` | `/api/balances/monthly` | Monthly balance breakdown |
| `POST` | `/api/users/signup` | Create user account |
| `POST` | `/api/users/link` | Link Telegram account |
| `POST` | `/api/users/token` | Generate auth token |

All endpoints except signup require a JWT token in the `Authorization: Bearer <token>` header.

---

## Project Structure

```
expense-management-app/
├── app/
│   ├── __init__.py          # Flask app factory
│   ├── config.py            # Environment config
│   ├── extensions.py        # DB and migration setup
│   ├── api/                 # REST blueprints (expenses, incomes, users, balances)
│   ├── models/              # SQLAlchemy models
│   ├── services/            # Business logic (OCR, expenses, incomes, users)
│   └── utils/               # Helpers, validators, message templates
├── bot.py                   # Telegram bot entry point
├── run.py                   # Flask API entry point
├── .env.example             # Environment variable template
└── requirements.txt         # Python dependencies
```

---

## Deployment

The project uses GitHub Actions for CI/CD. On every push to `main`:

1. SSH into the VPS
2. Pull latest code and install dependencies
3. Restart services via PM2 (`pm2 restart api` and `pm2 restart bot`)
