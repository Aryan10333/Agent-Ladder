# Level 1: Agent loop + one tool

## Goal
Write the loop that turns a chat model into an agent, with no framework.

## Concepts
- **Tool schema:** a JSON description of a function (name, purpose, parameters). The model reads it like documentation.
- **Tool call:** the model doesn't run code. It replies with a *request* (`tool_calls`), and your code decides whether and how to run it.
- **Observation:** the tool's result goes back into the conversation as a `role: "tool"` message, and the model reads it on the next turn.
- **The loop:** call → act → observe → repeat, until the model answers in plain text. That loop is the whole definition of an agent.
- **History matters:** the assistant's tool-call message *must* stay in `messages`. Without it, the model sees a tool result for a request it doesn't remember making.
- **Guards:** a step limit stops infinite loops, and tool errors go back to the model as text so it can recover instead of your program crashing.

## Your task
1. Read [tools.py](../../levels/level1_agent_loop/tools.py): one tool, schema + function.
2. Implement the 4 TODOs in `run_agent()` in [agent.py](../../levels/level1_agent_loop/agent.py).
3. Make the tests pass, then run it against the real model.

## Run it
```bash
uv run pytest levels/level1_agent_loop -v
uv run python -m levels.level1_agent_loop.agent "What is 98765 * 4321 minus 17% of 250000?"
```

## Check yourself
- Ask it "What's the capital of Japan?" Does it (correctly) skip the tool?
- Remove "you MUST use the calculator" from `SYSTEM`. Does it still use the tool, or does it guess (and get it wrong)?
- Make the tool description vague (`"does stuff"`). What changes? This is why tool descriptions are a form of prompt.
- Which part of the loop does the *model* control, and which part does *your code* control? Where does safety belong?

## Going further
- Count the tokens/latency per step (Ollama returns `eval_count` and `total_duration` alongside `message`).
- Ask a question that needs two calculations. Does the model call the tool twice in one reply, or over two steps?
