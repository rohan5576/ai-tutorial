# Day 2: System Roles, Knowledge Injection & Temperature (Groq API)

This module demonstrates how to guide an LLM's behavior using the **`system` role** to provide custom domain context (like information about **InterviewGo**) and how to control output creativity using the **`temperature`** parameter.

---

## 1. Architecture & Execution Flow

```mermaid
flowchart TD
    A[.env File<br/>GROQ_API_KEY] -->|load_dotenv| B[Groq Client Initialized]
    C[System Message<br/>Context: InterviewGo details] --> E[Messages Payload List]
    D[User Message<br/>Prompt: 'Do you know InterviewGo'] --> E
    E --> F[chat.completions.create<br/>Model: openai/gpt-oss-120b<br/>Temperature: 2]
    F --> G[AI Response Output]
```

---

## 2. Knowledge Transfer (KT): Key Concepts

### A. System Role vs. User Role

When interacting with chat-based LLMs, messages are structured as a list of dictionaries, each containing a `role` and `content`:

* **`system` Role (Context & Persona):** Acts as the behind-the-scenes instruction manual. In this script, because the base model may not know what *InterviewGo* is, the `system` message injects that specific knowledge before the model reads the user's question.
* **`user` Role (The Query):** Represents the end user's input or question (`"Do you know InterviewGo"`).

### B. Temperature (`0.0` to `2.0`)

Temperature controls the randomness of the model's word (token) selection:

* **`0.0` – `0.3` (Deterministic / Factual):** The model sticks to the highest-probability words. Ideal for factual Q&A, coding, and strict context retrieval.
* **`0.7` – `1.0` (Balanced):** Natural, conversational responses with moderate variety.
* **`1.5` – `2.0` (High Creativity / High Risk):** Flattens token probabilities so rare words get chosen. Setting `temperature=2` produces highly unpredictable, creative, or sometimes chaotic output.

> **Notes on the code**
> * **Default temperature:** In the Groq API (and OpenAI-compatible SDKs), the default `temperature` when omitted is **`1.0`**, not `0`. The comment in the script saying "by default is 0" is incorrect.
> * **Unused import:** `from pathlib import Path` is imported on line 2 but is not used in the script.
> * **Tip for context Q&A:** Since this script tests whether the model uses the `system` prompt about *InterviewGo*, try lowering `temperature=2` to `temperature=0.2` if the responses become too random or hallucinated.

---

## 3. Code Breakdown

| Part | Code Snippet | What It Does |
| :--- | :--- | :--- |
| Imports | `import os`, `load_dotenv`, `Groq` | Imports OS utilities, the `.env` loader for secret management, and the official Groq SDK. |
| Load key | `load_dotenv()`<br>`my_api_key = os.getenv("GROQ_API_KEY")` | Loads environment variables from a local `.env` file and fetches the API key securely. |
| Guard | `if not my_api_key: raise ValueError(...)` | Fail-fast validation: stops the program immediately if the API key is missing. |
| Client | `client = Groq(api_key=my_api_key)` | Authenticates and creates the Groq API client instance. |
| Config | `model = "openai/gpt-oss-120b"`<br>`role = "user"`<br>`prompt = "Do you know InterviewGo"` | Configures the target LLM model and sets up variables for the user's message. |
| System message | `message_system = {"role": "system", ...}` | Injects custom knowledge into the model so it knows *InterviewGo* is an Android jobs/content app. |
| User message | `messages = {"role": role, "content": prompt}` | Formats the user's question into the standard dictionary structure expected by the API. |
| Message list | `message = [message_system, messages]` | Combines both dictionaries into an ordered list. The `system` message goes first to establish context before the `user` prompt. |
| Request | `client.chat.completions.create(..., temperature=2)` | Sends the model name, message list, and `temperature=2` to Groq's inference servers. |
| Output | `print(response.choices[0].message.content)` | Extracts and prints the text content of the first generated response choice. |

---

## 4. Setup & How to Run

### Prerequisites

1. Python 3.13+ and [uv](https://docs.astral.sh/uv/).
2. A valid Groq API key (get one at <https://console.groq.com>).

### Installation

From this folder (`week1/day2`):

```bash
uv sync
```

### Environment Configuration

Copy the template and add your key (the `.env` file is git-ignored and must never be committed):

```bash
cp .env.example .env
```

```env
GROQ_API_KEY=your_actual_groq_api_key_here
```

### Run the Script

```bash
uv run python src/day2/syst_temp.py
```

---

## 5. Expected Output Behavior

Because `message_system` explicitly defines **InterviewGo**, the model will use that injected context to answer something like *"Yes, InterviewGo is an Android app focused on Android jobs and Android content..."*. With `temperature=2`, expect the phrasing to vary wildly each time you run it.

---

## 6. Try It Yourself

- [ ] Change `temperature=2` to `0.2` and run it a few times. Is the answer stable now?
- [ ] Remove the system message and compare the answer with and without the injected context.
- [ ] Remove the unused `Path` import.
