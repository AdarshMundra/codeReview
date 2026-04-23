# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

AI Python Code Reviewer — a Streamlit web app that submits Python code to OpenAI GPT-4o and returns a structured review covering bugs, security issues, code quality, and performance, plus an improved version of the code.

## Commands

```bash
# Activate virtual environment (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py

# Run with a specific port
streamlit run app.py --server.port 8502
```

## Architecture

```
app.py        — Streamlit UI: layout, sample snippets, result rendering
reviewer.py   — OpenAI client, calls GPT-4o with json_object response format
prompts.py    — System prompt and user prompt builder
.env          — OPENAI_API_KEY (never commit this)
```

**Data flow:** `app.py` → `reviewer.review_code(code)` → `prompts.build_review_prompt(code)` → OpenAI GPT-4o → parsed JSON → `app.render_results(result)`.

**Response schema** (enforced via `response_format={"type": "json_object"}`):
```json
{
  "summary": "string",
  "score": 1-10,
  "bugs": [{"line", "severity", "issue", "fix"}],
  "security": [...],
  "quality": [...],
  "performance": [...],
  "improved_code": "string"
}
```

## Key Details

- Model: `gpt-4o` with `temperature=0.2` for consistent reviews
- The `.env` file must contain a valid `OPENAI_API_KEY`; `reviewer.py` raises `ValueError` if it's missing or still set to the placeholder
- Results are cached in `st.session_state["result"]` so they persist across rerenders
- Three built-in sample snippets demonstrate SQL injection, poor error handling, and O(n²) performance bugs
