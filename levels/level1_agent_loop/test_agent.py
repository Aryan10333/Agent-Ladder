"""Tests for your loop, using a scripted fake LLM (no Ollama needed)."""

from levels.level1_agent_loop.agent import MAX_STEPS, run_agent
from levels.level1_agent_loop.tools import calculator


class FakeLLM:
    """Returns pre-scripted replies and records every call it receives."""

    def __init__(self, replies):
        self.replies = list(replies)
        self.calls = []

    def __call__(self, messages, tools=None, **_):
        self.calls.append({"messages": [dict(m) for m in messages], "tools": tools})
        return self.replies.pop(0)


def tool_call(name, **args):
    return {"role": "assistant", "content": "", "tool_calls": [{"function": {"name": name, "arguments": args}}]}


def final(text):
    return {"role": "assistant", "content": text}


def test_calculator_tool():
    assert calculator("2 + 3 * 4") == "14"
    assert calculator("__import__('os')").startswith("ERROR")


def test_answers_directly_without_tools():
    llm = FakeLLM([final("Paris")])
    assert run_agent("Capital of France?", llm=llm, verbose=False) == "Paris"
    assert llm.calls[0]["tools"], "you must pass the tool schemas to the llm"


def test_runs_tool_and_feeds_result_back():
    llm = FakeLLM([tool_call("calculator", expression="6*7"), final("It is 42.")])
    assert run_agent("6 times 7?", llm=llm, verbose=False) == "It is 42."

    second_call = llm.calls[1]["messages"]
    assert second_call[-2].get("tool_calls"), "the assistant's tool-call message must be in history"
    assert second_call[-1]["role"] == "tool"
    assert second_call[-1]["content"] == "42"


def test_unknown_tool_does_not_crash():
    llm = FakeLLM([tool_call("weather", city="Pune"), final("Sorry, I can't check weather.")])
    assert run_agent("Weather?", llm=llm, verbose=False).startswith("Sorry")
    tool_msg = llm.calls[1]["messages"][-1]
    assert tool_msg["role"] == "tool" and "weather" in tool_msg["content"].lower()


def test_step_limit():
    llm = FakeLLM([tool_call("calculator", expression="1+1")] * (MAX_STEPS + 5))
    assert "step limit" in run_agent("loop forever", llm=llm, verbose=False).lower()
    assert len(llm.calls) == MAX_STEPS
