# -*- coding: utf-8 -*-
"""
Tool definitions for Function Calling.
The LLM uses these to decide which functions to call — it does NOT run them.
"""

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_os_info",
            "description": "Get information about the current operating system. Call this before generating a CLI command so the command fits the OS.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "execute_command",
            "description": "Execute a CLI command on the user's machine and return the output.",
            "parameters": {
                "type": "object",
                "properties": {
                    "command": {
                        "type": "string",
                        "description": "The CLI command to execute"
                    }
                },
                "required": ["command"]
            }
        }
    }
]
