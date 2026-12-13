from flask import Flask, request, jsonify
import os, requests

app = Flask(__name__)

@app.route("/")
def home():
    return "NFM Agent is live"

@app.route("/seo")
def seo():
    q = request.args.get("q", "NFM funeral services Soweto")
    key = os.environ.get("GROQ_API_KEY")
    r = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        json={"model": "llama-3.3-70b-versatile", "messages": [{"role": "user", "content": f"Write SEO title, meta description, and AEO answer for: {q}"}]},
        timeout=30
    )
    return jsonify(r.json())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
