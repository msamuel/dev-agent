from __future__ import annotations
from typing import Any

from openai import OpenAI

from config import AGENT_SYSTEM_PROMPT, OPENAI_API_KEY, OPENAI_MODEL
from memory import append_assistant_message, append_user_message, build_initial_messages
from tools import TOOL_SCHEMAS, call_tool

# Initialize the OpenAI client

client = OpenAI(api_key=OPENAI_API_KEY)


def extract_function_calls(response: Any) -> list[Any]:
    output = getattr(response, "output", []) or []
    return [item for item in output if getattr(item, "type", None) == "function_call"]


def run_agent_turn(messages: list[dict[str, Any]]) -> tuple[str, list[dict[str, Any]]]:
    response = client.responses.create(
        model=OPENAI_MODEL,
        input=messages,
        tools=TOOL_SCHEMAS,
    )

    while True:
        function_calls = extract_function_calls(response)

        if not function_calls:
            final_text = response.output_text
            append_assistant_message(messages, final_text)
            return final_text, messages

        tool_outputs: list[dict[str, Any]] = []

        for function_call in function_calls:
            result = call_tool(function_call.name, function_call.arguments)
            tool_outputs.append(
                {
                    "type": "function_call_output",
                    "call_id": function_call.call_id,
                    "output": result,
                }
            )

        response = client.responses.create(
            model=OPENAI_MODEL,
            previous_response_id=response.id,
            input=tool_outputs,
            tools=TOOL_SCHEMAS,
        )


def main() -> None:
    messages = build_initial_messages(AGENT_SYSTEM_PROMPT)

    while True:
        user_input = input("\nYou: ").strip()

        if user_input.lower() in {"exit", "quit"}:
            print("Bye.")
            break

        if not user_input:
            continue

        append_user_message(messages, user_input)
        answer, messages = run_agent_turn(messages)
        print(f"\nAgent: {answer}")


if __name__ == "__main__":
    main()