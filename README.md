# Jarvis: Streaming CLI Chatbot

Terminal chatbot built with Python and the Groq API (OpenAI-compatible).

## Features
- Real-time streaming responses
- Conversation memory (sliding window)
- Input token limit using tiktoken
- Token usage report

## Setup
    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    copy .env.example .env

Then add your Groq API key to .env.

## Run
    python chat_bot.py
