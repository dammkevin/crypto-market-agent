# Crypto Market Agent

An offline preview of a daily USD watchlist. All prices are fictional.
The change compares the latest sample with the sample 24 hours earlier.

## Run on macOS

Open this folder in VS Code. Open Terminal → New Terminal and run

    python3 -m venv .venv
    source .venv/bin/activate
    python main.py
    python -m unittest -v

Python 3.9+ is recommended. No additional packages or keys are needed.
In a new terminal, repeat the activation command. In VS Code, use
Python: Select Interpreter to select .venv if prompted.

Edit WATCHLIST in config.py to change the order or remove coins.
A symbol without sample data displays as unavailable.

## Publish

Run git status to verify the main branch. In the VS Code Command Palette,
choose Publish to GitHub, sign in, and select the private repository option
for crypto-market-agent. Confirm the files appear on GitHub.
Keep future keys in a local .env file and never commit credentials.

## Next milestone

Connect live prices, verify coin identities and quote timestamps, and test
Telegram delivery. Keep sample data separate from live results.
News summaries and daily scheduling are planned for later.
