"""Level 0: a chat REPL. Read this file fully; it's short.

Run:  uv run python -m levels.level0_chat.chat
Commands:  /forget  toggle sending history (see statelessness)
           /show    print the raw messages list
           /quit
"""

import json

from common.llm import MODEL, chat

SYSTEM = "You are a concise assistant. Answer in at most three sentences."


def main() -> None:
    messages = [{"role": "system", "content": SYSTEM}]
    remember = True
    print(f"model={MODEL}  (/forget, /show, /quit)")

    while True:
        user = input("\nyou> ").strip()
        if user == "/quit":
            break
        if user == "/forget":
            remember = not remember
            print(f"[history {'ON' if remember else 'OFF'}]")
            continue
        if user == "/show":
            print(json.dumps(messages, indent=2))
            continue

        messages.append({"role": "user", "content": user})
        # With history OFF we send only the system prompt + the latest message.
        to_send = messages if remember else [messages[0], messages[-1]]
        reply = chat(to_send)
        messages.append(reply)
        print(f"bot> {reply['content']}")


if __name__ == "__main__":
    main()
