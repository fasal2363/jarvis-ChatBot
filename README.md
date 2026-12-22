# Jarvis: Streaming CLI Chatbot

A terminal chatbot built with Python and the Groq API (OpenAI-compatible). It streams replies in real time, limits input size with token counting, and manages conversation memory with a sliding window.

## Features

- **Real-time streaming:** replies appear piece by piece as the model generates them
- **Custom persona:** a system prompt makes the bot introduce itself as "Jarvis" and give short answers
- **Conversation memory:** the full message history is resent on each request, so the bot remembers context
- **Sliding-window memory:** only the system prompt and the last 4 messages are kept, which controls context size and cost
- **Input token limit:** each user message is counted with `tiktoken` and rejected if it exceeds 300 tokens
- **Token usage report:** at the end of a session it prints the conversation history and total tokens consumed
- **Secure key handling:** the API key is loaded from a `.env` file and never committed

## Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3 |
| LLM provider | Groq API (OpenAI-compatible endpoint) |
| Model | `openai/gpt-oss-20b` |
| API client | `openai` Python SDK |
| Token counting | `tiktoken` |
| Config / secrets | `python-dotenv` |

## How It Works

1. The user types a message in the terminal.
2. The message is token-counted with `tiktoken`. If it is over the limit, it is rejected.
3. The message is added to the history (`self.msgs`) with the role `user`.
4. The whole history is sent to the Groq API with `stream=True`.
5. The reply arrives as small chunks (`chunk.choices[0].delta.content`). Each piece is printed immediately and joined into the full reply.
6. The full reply is saved to the history with the role `assistant`.
7. The history is trimmed to the system prompt plus the last 4 messages (sliding window).
8. When the user types `q`, the session ends and a report is printed.

```
User input -> token check -> history -> Groq API (stream) -> print chunks -> save reply -> trim history
```

## Project Structure

```
chat_bot/
├── chat_bot.py        # ChatBot class and CLI loop
├── requirements.txt   # Python dependencies
├── .env.example       # Template for your API key
├── .gitignore         # Keeps .env and cache files out of Git
└── README.md
```

## Setup

**Requirements:** Python 3.9 or newer and a free Groq API key from [console.groq.com](https://console.groq.com).

```bash
git clone https://github.com/YOUR_USERNAME/jarvis-chatbot.git
cd jarvis-chatbot

python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS / Linux

pip install -r requirements.txt

copy .env.example .env        # Windows
# cp .env.example .env        # macOS / Linux
```

Open `.env` and add your key:

```
GROQ_API_KEY=your_key_here
```

## Usage

```bash
python chat_bot.py
```

```
ask something : (use "q" to terminate) hello
Hello! I'm Jarvis, your helpful assistant. How can I help you today?
ask something : (use "q" to terminate) q
you consumed 169 tokens
thank you and have a nice day
```

Type `q` to quit.

## Configuration

These values are set in `chat_bot.py`:

| Setting | Where | Default | Meaning |
|---|---|---|---|
| Model | `bot()` | `openai/gpt-oss-20b` | Groq model used for replies |
| History size | `trim_msg(max_num=4)` | 4 | Number of recent messages kept |
| Input limit | `chat()` | 300 tokens | Longest allowed user message |
| System prompt | `__init__` | Jarvis persona | Controls tone and behaviour |

## Security

- The API key is stored in `.env`, which is listed in `.gitignore` and never pushed to GitHub
- `.env.example` contains only a placeholder value
- Input length is capped to reduce abuse and unexpected token costs

## Known Limitations

- Memory is short: with a window of 4 messages, the bot forgets anything older than the last two exchanges
- A message over the token limit ends the session instead of just being rejected
- Token counting uses the `cl100k_base` encoding, which is an estimate and may differ slightly from the provider's count
- No automatic retry or error handling for network or API failures

## Roadmap

- [ ] Summary-based memory (compress old messages instead of deleting them)
- [ ] Error handling and retries for API failures
- [ ] `/reset` and `/help` commands
- [ ] Unit tests with `pytest`
- [ ] Prompt-injection testing and hardening of the system prompt
- [ ] Web interface (Streamlit or Flask)

## What I Learned

- Calling an LLM through an OpenAI-compatible API by changing `base_url`, `api_key` and `model`
- How message roles (`system`, `user`, `assistant`) work and why the full history must be resent
- Streaming responses with chunks and `delta` objects
- Tokens, context windows and the trade-offs of sliding-window memory
- Managing secrets with environment variables

## License

MIT (add a LICENSE file if you want to publish it under this license)
