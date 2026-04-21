from __future__ import annotations
from typing import Any


def build_initial_messages(system_prompt: str) -> list[dict[str, Any]]:
    return [
        {
            "role": "system",
            "content": system_prompt,
        }
    ]


def append_user_message(messages: list[dict[str, Any]], text: str) -> None:
    messages.append(
        {
            "role": "user",
            "content": text,
        }
    )


def append_assistant_message(messages: list[dict[str, Any]], text: str) -> None:
    messages.append(
        {
            "role": "assistant",
            "content": text,
        }
    )