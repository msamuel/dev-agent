from __future__ import annotations
import os

from dotenv import load_dotenv

load_dotenv()
 
def get_env(name: str, default: str | None = None) -> str:
    value = os.getenv(name, default)
    if value is None or value.strip() == "":
        raise ValueError(f"Missing required environment variable: {name}")
    return value.strip()


OPENAI_API_KEY: str = get_env("OPENAI_API_KEY")
OPENAI_MODEL: str = get_env("OPENAI_MODEL", "gpt-5.4-mini")
AGENT_SYSTEM_PROMPT: str = get_env(
    "AGENT_SYSTEM_PROMPT",
    "You are a concise, practical, tool-using assistant.",
)

