import gradio as gr
import requests
from fastapi import FastAPI

# Local Ollama endpoint (fixed)
LOCAL_OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"

# Chat function
def chat_with_qwen(prompt: str):
    if not prompt:
        return "Please enter a message."

    try:
        data = {
            "model": "qwen:0.5b",   
            "prompt": prompt,
            "stream": False
        }

        response = requests.post(LOCAL_OLLAMA_ENDPOINT, json=data)
        response.raise_for_status()

        return response.json().get("response", "No response generated.")
    except Exception as e:
        return f"Error: {str(e)}"

# Gradio Interface
gui = gr.Interface(
    fn=chat_with_qwen,
    inputs=gr.Textbox(lines=3, label="Your Message", placeholder="Ask something..."),
    outputs=gr.Textbox(label="Assistant Response"),
    title="Local Qwen AI Assistant",
    description="Runs fully on your device using Ollama + Qwen model."
)

# FastAPI App
app = FastAPI(title="Local Qwen AI")
app = gr.mount_gradio_app(app, gui, path="/")
