from flask import Flask, request, jsonify
import os, requests

app = Flask(__name__)
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
WHATSAPP_NUMBER = "27603882333"

HTML = """
<!DOCTYPE html>
<html><head><meta name="viewport" content="width=device-width, initial-scale=1">
<title>NFM Labor Justice Desk - AI Assistant</title>
<style>
body{font-family:Arial;background:#0f172a;color:white;padding:20px;max-width:700px;margin:auto}
h1{color:#facc15;font-size:26px;margin-bottom:2px}
p{color:#cbd5e1}
input,select{width:100%;padding:14px;border-radius:10px;border:none;font-size:16px;margin:8px 0;box-sizing:border-box}
button{width:100%;padding:14px;background:#facc15;border:none;border-radius:10px;font-weight:bold;font-size:17px;cursor:pointer}
.quick{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}
.quick button{width:auto;background:#1e293b;color:white;padding:9px 12px;font-size:13px;border:1px solid #334155}
.card{background:white;color:#111;padding:16px;border-radius:12px;margin-top:16px;white-space:pre-wrap;line-height:1.6}
.wa{display:block;text-align:center;background:#25D366;color:white;padding:14px;border-radius:10px;text-decoration:none;font-weight:bold;margin-top:14px;font-size:16px}
.call{display:block;text-align:center;background:#2563eb;color:white;padding:14px;border-radius:10px;text-decoration:none;font-weight:bold;margin-top:10px;font-size:16px}
.contact,.join{background:#1e293b;padding:16px;border-radius:12px;margin-top:14px;line-height:1.7}
.join h2{color:#facc15;margin:0 0 5px 0}
.contact a{color:#facc15;text-decoration:none;font-weight:bold}
small{color:#94a3b8}
</style></head><body>
<h1>⚖️ NFM Labor Justice Desk</h1>
<p>Ask about workers rights, unfair dismissal, UIF, CCMA, joining NFM.</p>
<input id="q" placeholder="e.g. What to do if I am unfairly dismissed?" />
<button onclick="ask()">Ask NFM AI →</button>
<div class="quick">
<button onclick="quick('What to do if I am unfairly dismissed?')">Unfair Dismissal</button>
<button onclick="quick('How do I claim UIF?')">UIF</button>
<button onclick="quick('How do I join NFM?')">Join NFM</button>
<button onclick="quick('How to report unfair labour practice at CCMA?')">CCMA</button>
<button onclick="quick('What are my rights if my boss does not pay me?')">Not Paid</button>
</div>
<div id="out"></div>
<div class="join">
<h2>📝 Join NFM Today</h2>
<p style="margin:0">Fill in and we will WhatsApp you back.</p>
<input id="name" placeholder="Your Full Name" />
<input id="phone" placeholder="Your Phone e.g. 060 388 2333" />
<select id="issue"><option>Unfair Dismissal</option><option>Not Paid / Salary Issue</option><option>UIF Help</option><option>CCMA Case</option><option>Join NFM Membership</option><option>Other</option></select>
<button onclick="joinNFM()" style="background:#25D366;color:white">Send to NFM on WhatsApp →</button>
</div>
<a class="wa" href="https://wa.me/WHATSAPP_NUMBER" target="_blank">💬 Chat to NFM on WhatsApp</a>
<a class="call" href="tel:+27603882333">📞 Call NFM: 060 388 2333</a>
<div class="contact">
<b>📞 Contact NFM Labor Justice Desk</b><br>
Soweto • Gauteng • South Africa<br>
WhatsApp / Call: <a href="tel:+27603882333">060 388 2333</a><br>
Open: Mon - Fri • 08:00 - 17:00
</div>
<small>NFM Labor Justice Desk • Built for workers</small>
<script>
function quick(t){ document.getElementById('q').value=t; ask(); }
function joinNFM(){
  let n=document.getElementById('name').value||'No name';
  let p=document.getElementById('phone').value||'No phone';
  let i=document.getElementById('issue').value;
  let msg='Hi NFM! I want to join / get help. Name: '+n+' | Phone: '+p+' | Issue: '+i;
  window.open('https://wa.me/27603882333?text='+encodeURIComponent(msg),'_blank');
}
async function ask(){
  let q=document.getElementById('q').value || 'NFM labor justice desk';
  document.getElementById('out').innerHTML='<div class="card">Thinking... ⏳</div>';
  let r=await fetch('/seo?q='+encodeURIComponent(q));
  let d=await r.json();
  document.getElementById('out').innerHTML='<div class="card"><b>'+q+'</b><br><br>'+(d.result||JSON.stringify(d))+'</div>';
}
</script></body></html>
""".replace("WHATSAPP_NUMBER", WHATSAPP_NUMBER)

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
