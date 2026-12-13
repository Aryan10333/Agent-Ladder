"""Minimal Ollama chat client: one function, raw HTTP, nothing hidden.

Ollama's /api/chat takes a list of messages (and optionally tools) and
returns ONE assistant message. That's all an LLM call is.
"""

import os

import httpx

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
MODEL = os.getenv("MODEL", "qwen3:8b")
TIMEOUT_S = 120  # never let a single call hang forever


def chat(messages: list[dict], tools: list[dict] | None = None, think: bool = False) -> dict:
    """Send the conversation so far; return the model's next message.

    Returns a dict like:
      {"role": "assistant", "content": "...", "tool_calls": [...]}   # tool_calls only if it wants a tool
    """
    payload = {
        "model": MODEL,
        "messages": messages,
        "stream": False,
        "think": think,  # qwen3 can "think" before answering; off by default for speed
        "options": {"temperature": 0},  # deterministic-ish: easier to debug agents
    }
    if tools:
        payload["tools"] = tools

    resp = httpx.post(f"{OLLAMA_URL}/api/chat", json=payload, timeout=TIMEOUT_S)
    resp.raise_for_status()
    return resp.json()["message"]
