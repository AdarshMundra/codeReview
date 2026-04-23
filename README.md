# AI Python Code Reviewer

An AI-powered code review tool built with **Python**, **Streamlit**, and **OpenAI GPT-4o**. Paste any Python code and get an instant structured review covering bugs, security vulnerabilities, code quality, and performance — plus an improved version of your code.

---

## Features

- **Bug Detection** — identifies logic errors and common mistakes
- **Security Analysis** — flags SQL injection, hardcoded secrets, insecure practices
- **Code Quality** — checks PEP 8 compliance, readability, and best practices
- **Performance** — spots inefficient algorithms and unnecessary operations
- **Score (1–10)** — overall quality rating with color-coded badge
- **Improved Code** — full rewritten version with all fixes applied
- **Download** — save the improved code as a `.py` file
- **Sample Snippets** — three built-in examples to try instantly

---

## Project Structure

```
ai-code-reviewer/
├── src/
│   ├── __init__.py
│   ├── reviewer.py       # OpenAI API call and JSON parsing
│   └── prompts.py        # System prompt and user prompt builder
├── assets/               # Static files (screenshots, icons)
├── app.py                # Streamlit UI entry point
├── requirements.txt      # Python dependencies
├── .env                  # Your API key (not committed)
├── .env.example          # Template for .env
├── .gitignore
└── README.md
```

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-username/ai-code-reviewer.git
cd ai-code-reviewer
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up your API key

Copy the example env file and add your OpenAI key:

```bash
cp .env.example .env
```

Edit `.env`:

```
OPENAI_API_KEY=sk-...your-key-here...
```

Get your key at [platform.openai.com/api-keys](https://platform.openai.com/api-keys).

### 5. Run the app

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`.

---

## How It Works

1. You paste Python code into the editor (or pick a sample snippet)
2. The app sends it to **GPT-4o** with a structured system prompt
3. GPT-4o returns a JSON response with categorised issues and improved code
4. Streamlit renders the results with color-coded severity cards

---

## Tech Stack

| Layer    | Technology          |
|----------|---------------------|
| UI       | Streamlit           |
| AI Model | OpenAI GPT-4o       |
| Language | Python 3.10+        |
| Config   | python-dotenv       |

---

## Requirements

- Python 3.10+
- OpenAI API key (GPT-4o access)
