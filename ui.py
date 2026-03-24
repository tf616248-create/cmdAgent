# -*- coding: utf-8 -*-
"""
Gradio UI for CmdAgent v2.
"""

import gradio as gr

from agent import run_agent

CUSTOM_CSS = """
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&family=Space+Grotesk:wght@300;400;600&display=swap');

body, .gradio-container {
    background: #0d0d0d !important;
    color: #e0e0e0;
    font-family: 'Space Grotesk', sans-serif;
}

.header {
    text-align: center;
    padding: 2rem 0 1rem;
}

.header h1 {
    font-family: 'JetBrains Mono', monospace;
    font-size: 2rem;
    color: #00ff88;
    letter-spacing: 2px;
    margin: 0;
}

.header p {
    color: #666;
    font-size: 0.9rem;
    margin-top: 0.4rem;
}

.tag {
    display: inline-block;
    background: #00ff8820;
    border: 1px solid #00ff8840;
    color: #00ff88;
    font-size: 0.7rem;
    padding: 2px 8px;
    border-radius: 20px;
    font-family: 'JetBrains Mono', monospace;
    margin: 0 4px;
}

label {
    color: #888 !important;
    font-size: 0.8rem !important;
    font-family: 'JetBrains Mono', monospace !important;
    text-transform: uppercase;
    letter-spacing: 1px;
}

textarea, input {
    background: #111 !important;
    border: 1px solid #222 !important;
    color: #e0e0e0 !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.9rem !important;
    border-radius: 6px !important;
}

textarea:focus, input:focus {
    border-color: #00ff8860 !important;
    box-shadow: 0 0 0 2px #00ff8815 !important;
}

button.primary {
    background: #00ff88 !important;
    color: #0d0d0d !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-weight: 700 !important;
    border: none !important;
    border-radius: 6px !important;
    letter-spacing: 1px;
    transition: all 0.2s !important;
}

button.primary:hover {
    background: #00cc6a !important;
    transform: translateY(-1px) !important;
}
"""


def create_interface() -> gr.Blocks:
    with gr.Blocks(css=CUSTOM_CSS, title="CmdAgent v2") as app:

        gr.HTML("""
        <div class="header">
            <h1>⚡ CMDAGENT v2</h1>
            <p>Natural language → CLI commands, powered by</p>
            <span class="tag">Function Calling</span>
            <span class="tag">GPT-4o-mini</span>
            <span class="tag">Live Execution</span>
        </div>
        """)

        with gr.Row():
            with gr.Column(scale=2):
                instruction_input = gr.Textbox(
                    label="// instruction",
                    placeholder="e.g. show me all files in this folder, check disk usage...",
                    lines=3
                )
                run_btn = gr.Button("▶ RUN AGENT", variant="primary")

            with gr.Column(scale=3):
                log_output = gr.Textbox(
                    label="// agent log",
                    lines=8,
                    interactive=False
                )

        with gr.Row():
            with gr.Column():
                command_output = gr.Textbox(
                    label="// generated command",
                    interactive=False,
                    lines=2
                )
            with gr.Column():
                exec_output = gr.Textbox(
                    label="// execution output",
                    interactive=False,
                    lines=4
                )

        shared_args = dict(
            fn=run_agent,
            inputs=instruction_input,
            outputs=[log_output, command_output, exec_output]
        )
        run_btn.click(**shared_args)
        instruction_input.submit(**shared_args)

    return app
