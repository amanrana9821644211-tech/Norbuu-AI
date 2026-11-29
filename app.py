import os
from flask import Flask, render_template, request, jsonify
from openai import OpenAI

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 1 * 1024 * 1024

def get_client():
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        raise RuntimeError("OPENAI_API_KEY is not configured on the server.")
    return OpenAI(api_key=key)

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/api/health")
def health():
    return jsonify({"ok": True, "configured": bool(os.environ.get("OPENAI_API_KEY"))})

@app.post("/api/chat")
def chat():
    body = request.get_json(silent=True) or {}
    messages = body.get("messages", [])
    if not isinstance(messages, list) or not messages:
        return jsonify({"error": "Please enter a message."}), 400
    # Keep a small, validated conversation window.
    clean = []
    for item in messages[-12:]:
        if not isinstance(item, dict):
            continue
        role, content = item.get("role"), item.get("content")
        if role not in ("user", "assistant") or not isinstance(content, str):
            continue
        content = content.strip()[:6000]
        if content:
            clean.append({"role": role, "content": content})
    if not clean or clean[-1]["role"] != "user":
        return jsonify({"error": "The latest message must be from you."}), 400

    instructions = (
        "You are NorBuu, a helpful personal AI assistant. Be clear, kind, accurate, "
        "and age-appropriate. Explain uncertainty and do not claim to perform actions "
        "you cannot perform. Do not request passwords, API keys, or sensitive personal data."
    )
    try:
        client = get_client()
        response = client.responses.create(
            model=os.environ.get("OPENAI_MODEL", "gpt-4.1-mini"),
            instructions=instructions,
            input=clean,
            max_output_tokens=700,
        )
        return jsonify({"reply": response.output_text})
    except Exception as exc:
        # Do not expose server internals or credentials to the browser.
        app.logger.exception("AI request failed")
        return jsonify({"error": "AI request failed. Check the server configuration and try again."}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
