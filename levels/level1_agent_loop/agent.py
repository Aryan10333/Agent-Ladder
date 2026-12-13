"""Level 1: the agent loop. YOU write run_agent().

Run:   uv run python -m levels.level1_agent_loop.agent "What is 98765 * 4321 minus 17% of 250000?"
Test:  uv run pytest levels/level1_agent_loop -v     (no model needed; uses a fake LLM)

An agent is just this loop:

    messages = [system, user]
    repeat (at most MAX_STEPS times):
        reply = llm(messages, tools)
        append reply to messages
        if reply has no tool_calls:  -> it's the final answer, return it
        for each tool call:
            run the tool
            append {"role": "tool", "tool_name": ..., "content": result}
    give up (step limit hit)

Ollama's shape of a tool call inside `reply`:
    reply["tool_calls"] == [
        {"function": {"name": "calculator", "arguments": {"expression": "2+2"}}}
    ]
Note: `arguments` is already a dict in Ollama (OpenAI sends a JSON *string*).
"""

import sys
from collections.abc import Callable

from common.llm import chat
from levels.level1_agent_loop.tools import TOOL_SCHEMAS, TOOLS

MAX_STEPS = 6

SYSTEM = (
    "You are a careful assistant. You are bad at arithmetic, so for any calculation "
    "you MUST use the calculator tool. When you have the result, answer briefly."
)


def run_agent(question: str, llm: Callable = chat, verbose: bool = True) -> str:
    """Run the observe -> act loop until the model gives a final answer.

    `llm` has the same signature as common.llm.chat(messages, tools=...) -> message dict.
    Tests pass a fake one, so you never need the real model to check your loop.
    """
    messages = [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": question},
    ]

    for step in range(MAX_STEPS):
        # TODO 1: call the llm with the messages AND the tool schemas.
        # TODO 2: append the reply to messages (why must you do this? see the doc).
        # TODO 3: if the reply has no tool_calls, return its content.
        # TODO 4: for each tool call:
        #           - look up the function in TOOLS by name
        #           - handle an unknown tool name gracefully (tell the model, don't crash)
        #           - call it with **arguments
        #           - append a {"role": "tool", "tool_name": name, "content": result} message
        #         if verbose: print what's happening, e.g. f"[step {step}] calculator({args}) -> {result}"
        raise NotImplementedError("write the loop!")

    return "Stopped: hit the step limit without a final answer."


if __name__ == "__main__":
    q = " ".join(sys.argv[1:]) or "What is 98765 * 4321 minus 17% of 250000?"
    print("\nANSWER:", run_agent(q))
