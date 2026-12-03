# Local Qwen AI Assistant (FastAPI + Gradio + Ollama)

A lightweight local chat web application built with **FastAPI** and **Gradio**, backed by a local **Ollama** server running the `qwen:0.5b` model.

## Project Structure

```text
local-qwen-fastapi-gradio/
└── my_project/
    ├── requirements.txt
    └── app/
        └── main.py
```

- `my_project/app/main.py` — Defines `chat_with_qwen(prompt)` calling `http://localhost:11434/api/generate` with `model="qwen:0.5b"`, wraps it in a `gradio.Interface`, and mounts it at `/` on a `FastAPI` app (`gr.mount_gradio_app`).

## Setup & Usage

1. Install and start [Ollama](https://ollama.com/), then pull the `qwen:0.5b` model:
   ```bash
   ollama pull qwen:0.5b
   ```
2. Install Python dependencies:
   ```bash
   cd my_project
   pip install -r requirements.txt
   ```
3. Start the FastAPI/Gradio server:
   ```bash
   uvicorn app.main:app --reload
   ```
4. Open `http://127.0.0.1:8000/` in your browser.
