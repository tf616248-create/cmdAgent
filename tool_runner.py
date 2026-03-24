# -*- coding: utf-8 -*-
"""
Tool implementations — the actual functions that run locally.
The LLM decides WHEN to call them; we run them here.
"""

import json
import platform
import subprocess


def get_os_info() -> dict:
    """Returns info about the current OS."""
    return {
        "system": platform.system(),       # Windows / Linux / Darwin
        "version": platform.version(),
        "machine": platform.machine(),
        "python": platform.python_version()
    }


def execute_command(command: str) -> dict:
    """Executes a CLI command and returns stdout/stderr/returncode."""
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=10
        )
        return {
            "stdout": result.stdout.strip(),
            "stderr": result.stderr.strip(),
            "returncode": result.returncode
        }
    except subprocess.TimeoutExpired:
        return {"error": "Command timed out after 10 seconds"}
    except Exception as e:
        return {"error": str(e)}


def dispatch_tool(tool_name: str, tool_args: dict) -> str:
    """Router — calls the right function based on the LLM's decision."""
    if tool_name == "get_os_info":
        result = get_os_info()
    elif tool_name == "execute_command":
        result = execute_command(tool_args.get("command", ""))
    else:
        result = {"error": f"Unknown tool: {tool_name}"}
    return json.dumps(result)
