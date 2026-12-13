from flask import Flask, request, jsonify
import os, requests

app = Flask(__name__)
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")

HTML = """
<!DOCTYPE html>
<html><head><meta name="viewport" content="width=device-width, initial-scale=1">
<title>NFM Labor Justice Desk - AI Assistant</title>
<style>
body{font-family:Arial;background:#0f172a;color:white;padding:20px;max-width:700px;margin:auto}
h1{color:#facc15;font-size:26px}
p{color:#cbd5e1}
input{width:100%;padding:14px;border-radius:10px;border:none;font-size:16px;margin:10px 0}
button{width:100%;padding:14px;background:#facc15;border:none;border-radius:10px;font-weight:bold;font-size:17px}
.card{background:white;color:#111;padding:16px;border-radius:12px;margin-top:16px;white-space:pre-wrap;line-height:1.6}
small{color:#94a3b8}
</style></head><body>
<h1>⚖️ NFM Labor Justice Desk</h1>
<p>Ask about workers rights, unfair dismissal, UIF, CCMA, joining NFM.</p>
<input id="q" placeholder="e.g. What to do if I am unfairly dismissed?" />
<button onclick="ask()">Ask NFM AI →</button>
<div id="out"></div>
<small>NFM Labor Justice Desk • Soweto • Gauteng • South Africa</small>
<script>
async function ask(){
  let q=document.getElementById('q').value || 'NFM labor justice desk';
  document.getElementById('out').innerHTML='<div class="card">Thinking... ⏳</div>';
  let r=await fetch('/seo?q='+encodeURIComponent(q));
  let d=await r.json();
  document.getElementById('out').innerHTML='<div class="card"><b>'+q+'</b><br><br>'+(d.result||JSON.stringify(d))+'</div>';
}
</script></body></html>
"""

@app.route("/")
def home():
    return HTML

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
            json={"model": "openai/gpt-oss-120b","messages": [{"role": "user", "content": prompt}],"temperature": 0.7},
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
