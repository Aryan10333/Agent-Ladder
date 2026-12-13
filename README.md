# Agent Ladder

Hands-on practice for agentic AI. Each level adds **one** concept, and you write the core logic yourself.
Everything runs on a local model through [Ollama](https://ollama.com), so it costs nothing to experiment.

## Setup

```bash
ollama pull qwen3:8b      # ~5.2 GB; fits an 8 GB GPU
uv sync                   # creates .venv with httpx + pytest
uv run python levels/level0_chat/chat.py
```

Settings (environment variables, all optional):

| Variable | Default | Meaning |
|---|---|---|
| `OLLAMA_URL` | `http://localhost:11434` | Ollama server |
| `MODEL` | `qwen3:8b` | Model used by every level |

## Levels

| # | Level | Concept | Doc | Status |
|---|---|---|---|---|
| 0 | Raw chat call | Messages, roles, statelessness | [level 0](docs/levels/level0-chat.md) | ready |
| 1 | Agent loop + one tool | Tool schemas, `tool_calls`, observe → act loop | [level 1](docs/levels/level1-agent-loop.md) | ready |
| 2 | Multiple tools + errors | Tool choice, bad calls, retries, step limits | — | planned |
| 3 | ReAct / planning | Reason-then-act, plan-and-execute | — | planned |
| 4 | Memory | Context window vs. long-term (vector) memory | — | planned |
| 5 | Real tools | Files, web, code execution, sandboxing | — | planned |
| 6 | Multi-agent | Supervisor/worker, handoffs, shared state | — | planned |
| 7 | Framework | Rebuild level 6 in LangGraph | — | planned |
| 8 | MCP | Expose tools as an MCP server | — | planned |
| 9 | Evals + guardrails | Success metrics, traces, cost/latency | — | planned |

## Level doc layout

Every level doc uses the same sections:
**Goal** · **Concepts** · **Your task** · **Run it** · **Check yourself** · **Going further**

## Ground rules

- No agent frameworks until level 7: you build what they hide first.
- Every LLM call has a timeout, and every loop has a step limit.
