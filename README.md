# AssignmentBot — Django + ChatterBot Terminal Client

**Author:** Gaurab Karki  
**Course:** MSCS - Advanced AI  

## Overview

A terminal-based chatbot that uses **Django** as the backend framework (including ORM/database persistence) and **ChatterBot** as the machine-learning conversational engine. The user types messages at the command line and the bot replies in real time.

## Project Structure

```
chatbot_project/
├── chat_client.py          # Main terminal client (run this)
├── manage.py               # Django management script
├── requirements.txt        # Python dependencies
├── README.md               # This file
├── chatbot_django/         # Django project settings
│   ├── settings.py         # App config + ChatterBot config
│   └── urls.py
└── chatbot_app/            # Django app
    └── bot.py              # ChatBot factory + training logic
```

## Setup Instructions

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Install the spaCy English model

```bash
python -m spacy download en_core_web_sm
```

### 3. Apply database migrations

```bash
python manage.py migrate
```

### 4. Run the terminal client

```bash
python chat_client.py
```

## Example Session

```
user: Good morning! How are you doing?
bot: I am doing very well, thank you for asking.
user: You're welcome.
bot: Do you like hats?
user: quit
bot: Goodbye! Have a great day.
```

## Commands

| Command | Action              |
|---------|---------------------|
| `help`  | Show help text      |
| `quit`  | Exit the session    |
| `exit`  | Exit the session    |

## How It Works

1. `chat_client.py` bootstraps Django, then calls `chatbot_app/bot.py` to create and train the bot.
2. The bot is backed by `DjangoStorageAdapter` — all statements are stored in SQLite via Django's ORM.
3. The `BestMatch` logic adapter finds the closest matching training statement and returns its paired response.
4. Training uses ChatterBot's built-in English corpora (`greetings`, `conversations`).
