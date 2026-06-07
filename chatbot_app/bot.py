"""
bot.py

ChatBot factory and training logic.
Called by chat_client.py at startup.
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'chatbot_django.settings')
django.setup()

from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer


def create_bot():
    """Create and return a ChatBot instance backed by Django's database."""
    bot = ChatBot(
        'AssignmentBot',
        storage_adapter='chatterbot.storage.DjangoStorageAdapter',
        logic_adapters=[
            {
                'import_path': 'chatterbot.logic.BestMatch',
                'default_response': 'I am sorry, I do not understand. Could you rephrase that?',
                'maximum_similarity_threshold': 0.90,
            }
        ],
        read_only=True,
    )
    return bot


def train_bot(bot):
    """Train the bot on built-in English conversation corpora."""
    trainer = ChatterBotCorpusTrainer(bot)

    print("Training bot on English corpora — please wait...")

    trainer.train('chatterbot.corpus.english.greetings')
    trainer.train('chatterbot.corpus.english.conversations')

    print("Training complete.\n")
