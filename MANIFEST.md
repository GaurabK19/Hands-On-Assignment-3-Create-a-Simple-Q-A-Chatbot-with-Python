# Project Manifest

## File List

| File | Description |
|------|-------------|
| `chat_client.py` | Main entry point — run this to start chatting |
| `manage.py` | Django management script |
| `requirements.txt` | Python package dependencies |
| `MANIFEST.md` | This file |
| `chatbot_django/settings.py` | Django and ChatterBot configuration |
| `chatbot_django/urls.py` | URL routing |
| `chatbot_django/wsgi.py` | WSGI application entry point |
| `chatbot_app/bot.py` | ChatBot factory and corpus training logic |
| `chatbot_app/models.py` | Django models (placeholder) |
| `chatbot_app/apps.py` | App configuration |
| `db.sqlite3` | SQLite database (auto-generated on first run) |

## Setup Commands

```bash
# 1. Install dependencies
pip3 install -r requirements.txt

# 2. Download the spaCy English language model
python3 -m spacy download en_core_web_sm

# 3. Create the database tables
python3 manage.py migrate

# 4. Run the chatbot
python3 chat_client.py
```

## Usage

Type any message at the `user:` prompt and press Enter.
Type `help` for available commands, `quit` to exit.
