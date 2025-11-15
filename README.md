# Week01 Project – High-Level Overview

This is a simple, terminal-based chat app that uses Google’s Gemini model via LangChain. It loads your API key from a local `.env` file, starts an interactive prompt, and returns model responses until you type `exit`.

## Tech Stack
- Python (requires `>=3.13`)
- LangChain (`langchain[google-genai]`)
- Google GenAI SDK (`google-genai`)
- `python-dotenv` for environment variables
- `uv` for virtual environment and dependency management

## Prerequisites (macOS)
- `uv` installed
  - Homebrew: `brew install uv`
  - Or installer: `curl -LsSf https://astral.sh/uv/install.sh | sh`
- A Google API key with access to Gemini models (`GOOGLE_API_KEY`)

## Quick Start
1) Create the virtual environment:
```
uv venv
```

2) Activate it (zsh/bash):
```
source .venv/bin/activate
```

3) Install dependencies using `uv` and the lockfile:
```
uv sync
```
If you prefer `requirements.txt`, you can also run:
```
uv pip install -r requirements.txt
```

4) Configure your API key in `.env` (create the file in project root):
```
GOOGLE_API_KEY=your_api_key_here
```

5) Run the app:
```
uv run python main.py
```

You’ll see a prompt. Enter any query and press Enter. Type `exit` to quit.

## Project Structure
```
.
├── main.py               # Entry point: interactive CLI loop
├── pyproject.toml        # Project metadata and dependencies
├── uv.lock               # Locked dependency versions for reproducible installs
├── requirements.txt      # Optional dependency list (alternative to uv sync)
├── .python-version       # Project’s Python version hint
└── README.md             # This document
```

## Configuration Notes
- Environment variables are loaded from `.env` via `python-dotenv`.
- The model used is `gemini-2.5-flash` with provider `google-genai` (set in `main.py`).
- `requires-python` in `pyproject.toml` is `>=3.13`. `uv` will manage the appropriate interpreter for you.

## Troubleshooting
- "Unauthorized" or API errors: confirm `GOOGLE_API_KEY` is set in `.env` and valid.
- Import errors: ensure you ran `uv sync` (or `uv pip install -r requirements.txt`).
- If activation is inconvenient, you can skip step 2 and use `uv run` directly; it will use the managed environment.