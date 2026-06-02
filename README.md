# CLI AI Text Tool

A small Python CLI for experimenting with the Gemini API from the terminal.

The app accepts a text prompt and lets you choose one of four actions:

- `Summarize`
- `Explain`
- `Rewrite`
- `Generate ideas`

## Requirements

- Python 3
- A Gemini API key

## Setup

1. Create and activate a virtual environment if you want an isolated local setup.
2. Install dependencies:

```bash
pip install google-genai python-dotenv
```

3. Create a local `.env` file in the project root:

```env
GEMINI_API_KEY=your-api-key-here
```

The `.env` file is ignored by git and should not be committed.

## Run

```bash
python3 main.py
```

You will be prompted to:

1. Choose a mode
2. Enter your input text
3. Receive a generated response in the terminal

## Project Goal

This project is intentionally small. It exists as a simple practice app for learning how to:

- load secrets from environment variables
- call an AI API from Python
- structure a basic CLI workflow
