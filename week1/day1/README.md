# Day 1 — Connecting Python to an LLM via Groq

A small Python script that securely authenticates with Groq's cloud inference API, sends a structured chat message to a large language model, and prints the answer in the terminal.

Day 1 of my AI engineering learning journey.

## What it does

Every AI API call follows the same four phases:

1. **Load tools**: import the libraries.
2. **Unlock credentials**: read the API key from a local `.env` file.
3. **Package the prompt**: build the standard chat message list.
4. **Exchange data**: send it to the cloud model and read the reply.

## Project structure

```
week1/day1/
├── hello_llm.py      # the Day 1 script
├── pyproject.toml    # dependencies (groq, python-dotenv)
├── uv.lock
├── .env.example      # template for your secrets (copy to .env)
└── README.md
```

## Setup

Requires Python 3.13+ and [uv](https://docs.astral.sh/uv/).

```bash
# 1. Install dependencies
uv sync

# 2. Add your Groq API key (get one at https://console.groq.com)
cp .env.example .env
# then edit .env and set GROQ_API_KEY=...

# 3. Run
uv run hello_llm.py
```

`.env` is git-ignored. Never commit real keys.

## The script, line by line

```python
import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("Api key not found")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"
role = "user"
prompt = " Do you know InterviewGo"
messages = {"role": role, "content": prompt}
message = [messages]

response = client.chat.completions.create(model=model, messages=message)
print(response.choices[0].message.content)
```

| Lines | What it does |
|-------|--------------|
| `import os` | Built-in module for reading environment variables. |
| `from pathlib import Path` | Modern file-path helper (imported but unused today; useful later). |
| `from dotenv import load_dotenv` | Reads secrets from a `.env` file. |
| `from groq import Groq` | Official Groq client; handles networking and auth. |
| `load_dotenv()` | Loads the `.env` key-value pairs into the process environment. |
| `os.getenv("GROQ_API_KEY")` | Fetches the key, or `None` if it's missing. |
| `if not my_api_key: raise ...` | Fail-fast guard: stop immediately with a clear error. |
| `Groq(api_key=...)` | Creates the authenticated client. |
| `model = "openai/gpt-oss-120b"` | Which model on Groq's servers answers. |
| `messages` / `message` | Builds one message dict, then wraps it in a list. |
| `client.chat.completions.create(...)` | Sends the request and waits for the reply. |
| `response.choices[0].message.content` | Extracts just the text answer. |

## Key concepts

### Keeping secrets out of code

Hardcoding an API key in source is a security risk, because bots scan public repos for leaked keys. Instead:

- `load_dotenv()` loads a local `.env` file (excluded from Git via `.gitignore`).
- `os.getenv()` returns `None` when the key is missing, unlike `os.environ[...]`, which raises a cryptic `KeyError`.
- The explicit `if not my_api_key` check turns that into a readable error *before* any network request is made.

### Chat completions are stateless

The model doesn't remember earlier messages. To hold a conversation, you send the **entire history** as a list of message dictionaries on every request.

- `"system"`: sets behaviour and rules
- `"user"`: human input
- `"assistant"`: earlier model replies

Even for a single question the API expects a **list** of messages, so one dict is wrapped in `[...]`.

> **Naming tip:** in the script `messages` (plural) holds one dict and `message` (singular) holds the list. Clearer would be `single_message = {...}` and `messages = [single_message]`.

### Unpacking the response

`response.choices[0].message.content` walks four layers:

| Segment | Type | Meaning |
|---------|------|---------|
| `response` | `ChatCompletion` | The full envelope: request ID, token counts, etc. |
| `.choices[0]` | list item | The first (primary) candidate answer. |
| `.message` | `Message` | Holds `role="assistant"` and the text. |
| `.content` | `str` | The plain-text answer. |

## Try it yourself

- [ ] **System prompt:** add `{"role": "system", "content": "You are a strict technical interviewer."}` before the user message and see how the tone changes.
- [ ] **Clean imports:** remove the unused `Path` import, or use `Path(".env")` to verify the file path.
- [ ] **Token usage:** add `print(response.usage)` to see prompt and completion token counts.

## Stack

Python 3.13 · [Groq](https://groq.com) · [python-dotenv](https://github.com/theskumar/python-dotenv) · [uv](https://docs.astral.sh/uv/)
