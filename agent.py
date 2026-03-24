# -*- coding: utf-8 -*-
"""
Main agent loop with Function Calling.

Flow:
  1. Send user instruction + tool definitions to LLM
  2. LLM calls get_os_info → we run it, return result
  3. LLM generates the right command for the OS
  4. LLM calls execute_command → we run it, return output
"""

import json
import os

from openai import OpenAI

from tool_runner import dispatch_tool
from tools import tools

SYSTEM_PROMPT = (
    "You are a CLI expert. When a user asks for a command:\n"
    "1. ALWAYS call get_os_info first to know the OS\n"
    "2. Generate the appropriate command for that OS\n"
    "3. Then call execute_command to run it\n"
    "Be concise. Return only the command, no extra explanation."
)


def run_agent(instruction: str):
    """
    Generator that yields (log, command, output) tuples as the agent progresses.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        yield "❌ Missing OPENAI_API_KEY in .env", "", ""
        return

    client = OpenAI(api_key=api_key)

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user",   "content": instruction},
    ]

    log_lines = []
    final_command = ""
    execution_output = ""

    # ---- Step 1: first LLM call ----
    log_lines.append("🤖 Sending request to LLM...")
    yield "\n".join(log_lines), final_command, execution_output

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )

    # ---- Step 2: tool-calling loop ----
    while response.choices[0].finish_reason == "tool_calls":
        tool_calls = response.choices[0].message.tool_calls
        messages.append(response.choices[0].message)

        for tc in tool_calls:
            tool_name = tc.function.name
            tool_args = json.loads(tc.function.arguments) if tc.function.arguments else {}

            log_lines.append(f"🔧 LLM decided to call: `{tool_name}`")
            if tool_args:
                log_lines.append(f"   with args: {json.dumps(tool_args)}")
            yield "\n".join(log_lines), final_command, execution_output

            tool_result = dispatch_tool(tool_name, tool_args)
            parsed = json.loads(tool_result)

            if tool_name == "get_os_info":
                log_lines.append(f"✅ OS detected: {parsed.get('system')} {parsed.get('machine')}")
            elif tool_name == "execute_command":
                final_command = tool_args.get("command", "")
                if parsed.get("stdout"):
                    execution_output = parsed["stdout"]
                    log_lines.append("✅ Command executed successfully")
                elif parsed.get("stderr"):
                    execution_output = f"⚠️ {parsed['stderr']}"
                    log_lines.append("⚠️ Command returned an error")
                elif parsed.get("error"):
                    execution_output = f"❌ {parsed['error']}"
                    log_lines.append("❌ Execution failed")

            yield "\n".join(log_lines), final_command, execution_output

            messages.append({
                "role": "tool",
                "tool_call_id": tc.id,
                "content": tool_result
            })

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            tools=tools,
            tool_choice="auto"
        )

    # ---- Step 3: final answer ----
    final_text = response.choices[0].message.content or ""
    if final_text and not final_command:
        final_command = final_text.strip().strip("`")

    log_lines.append("✅ Done!")
    yield "\n".join(log_lines), final_command, execution_output
