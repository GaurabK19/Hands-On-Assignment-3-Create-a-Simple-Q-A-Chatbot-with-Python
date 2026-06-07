"""
chat_client.py

Terminal client for the Django/ChatterBot chatbot.
Run this script to start an interactive chat session.

Type 'quit' or 'exit' to end the session.
Type 'help' to see available commands.
"""

import os
import sys
import django

# Bootstrap Django before importing any models or ChatterBot components
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'chatbot_django.settings')
django.setup()

from chatbot_app.bot import create_bot, train_bot


WELCOME_BANNER = """
========================================
  AssignmentBot — Terminal Chat Client
========================================
Type 'quit' or 'exit' to end the session.
Type 'help' for available commands.
----------------------------------------
"""

HELP_TEXT = """
Commands:
  help   — Show this message
  quit   — Exit
  exit   — Exit
"""

EXIT_COMMANDS = {'quit', 'exit', 'q', 'bye', 'goodbye'}
HELP_COMMANDS  = {'help', '?', 'commands'}


def run_chat_session(bot):
    """Run the interactive chat loop."""
    print(WELCOME_BANNER)
    print("Bot is ready. Say something!\n")

    while True:
        try:
            user_input = input("user: ").strip()

            if not user_input:
                continue

            if user_input.lower() in EXIT_COMMANDS:
                print("\nbot: Goodbye! Have a great day.")
                print("\n--- Session ended ---")
                break

            if user_input.lower() in HELP_COMMANDS:
                print(HELP_TEXT)
                continue

            response = bot.get_response(user_input)
            print(f"bot: {response}\n")

        except KeyboardInterrupt:
            print("\n\nbot: Session interrupted. Goodbye!")
            break

        except EOFError:
            print("\n\nbot: Reached end of input. Goodbye!")
            break


def main():
    """Create, train, and launch the chatbot."""
    bot = create_bot()
    train_bot(bot)
    run_chat_session(bot)


if __name__ == '__main__':
    main()
