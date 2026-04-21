from __future__ import annotations

import json
from typing import Any, Callable


def get_weather(city: str) -> str:
    fake_weather = {
        "dallas": "Sunny, 78F",
        "new york": "Cloudy, 65F",
        "london": "Rainy, 58F",
    }
    return fake_weather.get(city.lower(), f"No weather data for {city}")


def add_numbers(a: float, b: float) -> str:
    return str(a + b)


TOOLS: dict[str, Callable[..., str]] = {
    "get_weather": get_weather,
    "add_numbers": add_numbers,
}


TOOL_SCHEMAS: list[dict[str, Any]] = [
    {
        "type": "function",
        "name": "get_weather",
        "description": "Get the current weather for a city",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {"type": "string"},
            },
            "required": ["city"],
            "additionalProperties": False,
        },
    },
    {
        "type": "function",
        "name": "add_numbers",
        "description": "Add two numbers together",
        "parameters": {
            "type": "object",
            "properties": {
                "a": {"type": "number"},
                "b": {"type": "number"},
            },
            "required": ["a", "b"],
            "additionalProperties": False,
        },
    },
]


def call_tool(name: str, arguments_json: str) -> str:
    if name not in TOOLS:
        return f"ERROR: unknown tool '{name}'"

    try:
        arguments = json.loads(arguments_json)
    except json.JSONDecodeError as exc:
        return f"ERROR: invalid JSON arguments: {exc}"

    try:
        result = TOOLS[name](**arguments)
        return result
    except Exception as exc:
        return f"ERROR: tool execution failed: {exc}"