# Level 0: Raw chat call

## Goal
See exactly what an LLM call is before you build anything on top of it.

## Concepts
- **Messages:** a conversation is just a list of `{"role", "content"}` dicts. The roles are `system` (instructions), `user` and `assistant`.
- **Stateless model:** the model remembers nothing between calls. "Memory" means *you* send the whole history every time.
- **Context window:** that history has a size limit, and every token you send costs time. This is the root of every memory design you'll see in level 4.

## Your task
1. Read [common/llm.py](../../common/llm.py) and [chat.py](../../levels/level0_chat/chat.py).
2. Run the REPL, tell it your name, then ask "what's my name?"
3. Type `/forget` and ask again. Then type `/show` and look at what's actually sent.
4. Change `SYSTEM` to something odd (e.g. "Answer only in pirate speak") and see how much the system prompt steers the model.

## Run it
```bash
uv run python -m levels.level0_chat.chat
```

## Check yourself
- Why did the model "forget" your name, when it never knew it in the first place?
- If a conversation runs to 200 turns, what grows, and what does that cost you?
- What happens to the first call's latency compared with later ones? (Hint: the model loads into VRAM.)

## Going further
- Set `"think": True` in `chat()` and print `reply.get("thinking")`. That's the model reasoning before it answers.
