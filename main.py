# -*- coding: utf-8 -*-
"""
CmdAgent v2 — entry point.
Run with:  python main.py
"""

from dotenv import load_dotenv

load_dotenv()

from ui import create_interface


def main():
    app = create_interface()
    app.launch(server_name="127.0.0.1", server_port=7860, debug=True)


if __name__ == "__main__":
    main()
