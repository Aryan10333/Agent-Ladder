"""Tools for level 1. A tool has two halves:

1. a SCHEMA: what the model sees (name, description, JSON-schema parameters)
2. a FUNCTION: what your code runs when the model asks for it

The model never runs anything. It only *asks*, and your loop decides to execute.
"""

import ast
import operator

_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
}


def calculator(expression: str) -> str:
    """Safely evaluate arithmetic like '12.5 * (3 + 4) ** 2'. Never uses eval()."""

    def ev(node):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
            if isinstance(node.op, ast.Pow) and abs(ev(node.right)) > 1000:
                raise ValueError("exponent too large")
            return _OPS[type(node.op)](ev(node.left), ev(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in _OPS:
            return _OPS[type(node.op)](ev(node.operand))
        raise ValueError(f"unsupported expression: {ast.dump(node)[:60]}")

    try:
        return str(ev(ast.parse(expression, mode="eval").body))
    except Exception as e:  # tool errors go BACK to the model as text, not up the stack
        return f"ERROR: {e}"


CALCULATOR_SCHEMA = {
    "type": "function",
    "function": {
        "name": "calculator",
        "description": "Evaluate an arithmetic expression exactly. Use for ANY math beyond trivial.",
        "parameters": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "Python-style arithmetic, e.g. '(1234 * 5678) / 7'",
                }
            },
            "required": ["expression"],
        },
    },
}

# name -> python function. Your loop uses this to dispatch.
TOOLS = {"calculator": calculator}
TOOL_SCHEMAS = [CALCULATOR_SCHEMA]
