from flask import Flask, request, jsonify
import os, requests

app = Flask(__name__)

GROQ_API_KEY = os.environ.get("GROQ_API_KEY")

@app.route("/")
def home():
    return "NFM Agent is live"

@app.route("/seo")
def seo():
    q = request.args.get("q", "NFM labor justice desk")
    
    prompt = f"""You are NFM Labor Justice Desk SEO / AEO Agent for South Africa.
    User question: {q}
    Give a short SEO title, a direct AEO answer in 2-3 sentences, and 3 key points.
    Speak simply, helpful, for workers in Soweto / Gauteng. Mention NFM Labor Justice Desk."""
    
    try:
        r = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type": "application/json"},
            json={
                "model": "openai/gpt-oss-120b",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.7
            },
            timeout=30
        )
        data = r.json()
        if "choices" not in data:
            return jsonify({"query": q, "groq_reply": data, "status": "groq_error"})
        text = data["choices"][0]["message"]["content"]
        return jsonify({"query": q, "result": text, "status": "live"})
    except Exception as e:
        return jsonify({"error": str(e), "status": "error"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
