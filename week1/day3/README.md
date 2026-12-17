# Day 3: Tokens, `max_tokens` & Usage Tracking (Groq API)

This module explains what **tokens** are, how to cap a reply's length with **`max_tokens`**, and how to read the exact token counts the API returns in **`response.usage`**.

---

## 1. Architecture & Execution Flow

```mermaid
flowchart TD
    A[.env File<br/>GROQ_API_KEY] -->|load_dotenv| B[Groq Client Initialized]
    C[prompt1, prompt2, prompt3] --> D[prompts list]
    D -->|for each prompt| E[Build user message]
    E --> F[chat.completions.create<br/>Model: openai/gpt-oss-120b<br/>Temperature: 2<br/>max_tokens: 50]
    F --> G[AI Response Text]
    F --> H[response.usage<br/>prompt / completion / total tokens]
```

---

## 2. Knowledge Transfer (KT): Key Concepts

### A. What are tokens?

LLMs don't read words or characters the way humans do. They split text into chunks called **tokens**.

* A token can be a whole word (`"Hi"`), part of a word (`"learn"` + `"ing"`), a space, or punctuation.
* **Rule of thumb (English):** 1 token ≈ 4 characters, or roughly **75 words ≈ 100 tokens**.
* APIs measure and bill usage in tokens, split into two categories:

| Field | Meaning |
| :--- | :--- |
| `prompt_tokens` (input) | Everything you send: `role`, `content`, and any `system` instructions |
| `completion_tokens` (output) | Everything the model generates back |
| `total_tokens` | `prompt_tokens + completion_tokens` |

Even `"Hi"` costs more than 1 prompt token, because the API adds a few formatting tokens for the chat template and role wrapper.

### B. `max_tokens`

`max_tokens=50` is a **hard ceiling on output tokens**. If the model hasn't finished by then, the reply is cut off mid-sentence. A 100-word essay is roughly 130+ tokens, so `prompt3` will be truncated.

### C. `response.usage`

Every response carries a `usage` object with the exact `prompt_tokens`, `completion_tokens` and `total_tokens`. Log it to understand cost and to tune `max_tokens`.

---

## 3. Code Breakdown

| Part | Code Snippet | What It Does |
| :--- | :--- | :--- |
| Setup | `load_dotenv()`, `os.getenv(...)`, `Groq(...)` | Same secure setup as Day 1 and 2: load the key from `.env`, fail fast if missing, create the client. |
| Prompts | `prompt1`, `prompt2`, `prompt3` | Three prompts of increasing length so you can compare token counts. |
| List | `prompts = [prompt1, prompt2, prompt3]` | Collects them so they can be looped over. |
| Loop | `for prompt in prompts:` | Builds the `{"role": "user", "content": prompt}` dict for each prompt. |
| Request | `create(..., temperature=2, max_tokens=50)` | Sends the request, capping the reply at 50 output tokens. |
| Usage | `usage = response.usage` | Grabs the token statistics returned by Groq. |
| Output | `print(f"Prompt: {prompt}-->your tokens: ...")` | Prints the prompt with its prompt, completion and total token counts. |

> **Notes on the code**
> * **Indentation bug:** `messages = [message]` and everything after it sit *outside* the `for` loop. The loop only reassigns `message` three times, so **only `prompt3` is ever sent to the API**. Indent the request and print lines inside the loop (see below).
> * **Default temperature:** When omitted, Groq's default `temperature` is `1.0`, not `0`. The comment in the script is wrong.
> * **Unused import:** `from pathlib import Path` is not used.
> * **Typo:** `prompt3` says "easy" instead of "essay".

### Fixed loop

```python
for prompt in prompts:
    messages = [{"role": role, "content": prompt}]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=2,
        max_tokens=50,
    )

    print(response.choices[0].message.content)
    usage = response.usage
    print(
        f"Prompt: {prompt} --> "
        f"prompt_tokens: {usage.prompt_tokens}, "
        f"completion_tokens: {usage.completion_tokens}, "
        f"total_tokens: {usage.total_tokens}\n"
    )
```

---

## 4. Setup & How to Run

### Prerequisites

1. Python 3.13+ and [uv](https://docs.astral.sh/uv/).
2. A valid Groq API key (get one at <https://console.groq.com>).

### Installation

From this folder (`week1/day3`):

```bash
uv sync
```

### Environment Configuration

Create a `.env` file (git-ignored, never commit it):

```env
GROQ_API_KEY=your_actual_groq_api_key_here
```

### Run the Script

```bash
uv run python src/day3/tokens_rohan.py
```

> On macOS/Linux use `/` in paths. `.\script.py` is Windows syntax and breaks in zsh/bash.

---

## 5. What to Notice When You Run It (after the loop fix)

1. **`prompt1` ("Hi"):** very few prompt tokens and a short reply, well under `max_tokens`.
2. **`prompt2` and `prompt3`:** more prompt tokens, and `completion_tokens` hits **50** because `max_tokens` is a hard ceiling, so the text is cut off.
3. **Hidden tokens:** `prompt_tokens` is always a little higher than the visible text suggests.

---

## 6. Try It Yourself

- [ ] Fix the loop indentation and confirm all three prompts print their usage.
- [ ] Raise `max_tokens` to `300` and see whether `prompt3` now finishes.
- [ ] Compare `prompt_tokens` against `len(prompt) / 4`. How close is the rule of thumb?
- [ ] Remove the unused `Path` import and fix the "easy" typo.
