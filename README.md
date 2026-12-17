# AI Tutorial

My hands-on AI engineering learning journey, one small project per day.

| Week | Day | Topic |
|------|-----|-------|
| 1 | [Day 1](week1/day1) | Connecting Python to an LLM via Groq: secure API keys, chat message format, reading the response |
| 1 | [Day 2](week1/day2) | System role (knowledge injection) and the `temperature` parameter |
| 1 | [Day 3](week1/day3) | Tokens: what they are, capping output with `max_tokens`, reading `response.usage` |

## Running a day's project

Each day is a self-contained [uv](https://docs.astral.sh/uv/) project. See its README for setup. API keys live in a local `.env` file, which is never committed; copy `.env.example` to get started.
