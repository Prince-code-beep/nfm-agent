from flask import Flask, request, jsonify
import os, requests

app = Flask(__name__)
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
WHATSAPP_NUMBER = "27603882333"
SITE_URL = "https://nfm-agent.onrender.com"

HTML = """
<!DOCTYPE html>
<html lang="en-ZA"><head>
<meta charset="utf-8">
<meta name="google-site-verification" content="e97feebef0609b95" />
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>NFM Labor Justice Desk | Unfair Dismissal, UIF, CCMA Help in Soweto, Gauteng</title>
<meta name="description" content="NFM Labor Justice Desk helps workers in Soweto, Gauteng with unfair dismissal, UIF claims, CCMA cases, unpaid salary and joining NFM. Free AI help + WhatsApp 060 388 2333.">
<meta name="keywords" content="NFM, labor justice desk, unfair dismissal Soweto, UIF claim South Africa, CCMA help, workers rights Gauteng, join NFM">
<link rel="canonical" href="https://nfm-agent.onrender.com/">
<meta property="og:title" content="NFM Labor Justice Desk | Workers Rights Help in Soweto">
<meta property="og:description" content="Unfairly dismissed? Not paid? Need UIF or CCMA help? Ask NFM AI free. WhatsApp 060 388 2333.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://nfm-agent.onrender.com/">
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Organization","name":"NFM Labor Justice Desk","url":"https://nfm-agent.onrender.com/","description":"NFM Labor Justice Desk helps workers in Soweto, Gauteng with unfair dismissal, UIF, CCMA and labour rights.","telephone":"+27603882333","address":{"@type":"PostalAddress","addressLocality":"Soweto","addressRegion":"Gauteng","addressCountry":"ZA"},"areaServed":"South Africa","sameAs":["https://wa.me/27603882333"]}
</script>
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
{"@type":"Question","name":"What to do if I am unfairly dismissed in South Africa?","acceptedAnswer":{"@type":"Answer","text":"Contact NFM Labor Justice Desk immediately. You have 30 days to refer an unfair dismissal to the CCMA. Keep your contract, payslips and dismissal letter."}},
{"@type":"Question","name":"How do I claim UIF in South Africa?","acceptedAnswer":{"@type":"Answer","text":"Apply for UIF at the Department of Employment and Labour with your ID, UI-19 form and proof of termination. NFM can help you prepare your documents."}},
{"@type":"Question","name":"How do I join NFM?","acceptedAnswer":{"@type":"Answer","text":"Fill in the Join NFM form on this site or WhatsApp 060 388 2333. NFM will contact you about membership and labour support."}},
{"@type":"Question","name":"How do I report unfair labour practice to CCMA?","acceptedAnswer":{"@type":"Answer","text":"Refer your case to CCMA within 90 days for unfair labour practice. NFM Labor Justice Desk in Soweto can help you complete the referral."}}
]}
</script>
<style>
body{font-family:Arial;background:#0f172a;color:white;padding:20px;max-width:700px;margin:auto}
h1{color:#facc15;font-size:26px;margin-bottom:2px}
h2{color:#facc15}
p{color:#cbd5e1}
input,select{width:100%;padding:14px;border-radius:10px;border:none;font-size:16px;margin:8px 0;box-sizing:border-box}
button{width:100%;padding:14px;background:#facc15;border:none;border-radius:10px;font-weight:bold;font-size:17px;cursor:pointer}
.quick{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}
.quick button{width:auto;background:#1e293b;color:white;padding:9px 12px;font-size:13px;border:1px solid #334155}
.card{background:white;color:#111;padding:16px;border-radius:12px;margin-top:16px;white-space:pre-wrap;line-height:1.6}
.wa{display:block;text-align:center;background:#25D366;color:white;padding:14px;border-radius:10px;text-decoration:none;font-weight:bold;margin-top:14px;font-size:16px}
.call{display:block;text-align:center;background:#2563eb;color:white;padding:14px;border-radius:10px;text-decoration:none;font-weight:bold;margin-top:10px;font-size:16px}
.contact,.join,.faq{background:#1e293b;padding:16px;border-radius:12px;margin-top:14px;line-height:1.7}
.contact a{color:#facc15;text-decoration:none;font-weight:bold}
small{color:#94a3b8}
</style></head><body>
<h1>⚖️ NFM Labor Justice Desk</h1>
<p><b>Unfair dismissal? UIF? CCMA? Not paid?</b> Ask NFM AI free — for workers in Soweto, Gauteng, South Africa.</p>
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
<div class="faq">
<h2>Common Questions Workers Ask NFM</h2>
<p><b>1. What to do if I am unfairly dismissed?</b><br>Contact NFM immediately. You have 30 days to refer to CCMA.</p>
<p><b>2. How do I claim UIF?</b><br>Apply with ID, UI-19 form and proof of termination. NFM helps you prepare.</p>
<p><b>3. How do I join NFM?</b><br>Fill the form below or WhatsApp 060 388 2333.</p>
<p><b>4. How do I report to CCMA?</b><br>Refer within 90 days for unfair labour practice. NFM helps you file.</p>
</div>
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
<small>NFM Labor Justice Desk • Built for workers • <a href="/llms.txt" style="color:#94a3b8">For AI / ChatGPT</a></small>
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

@app.route("/googlee97feebef0609b95.html")
def google_verify():
    return "google-site-verification: googlee97feebef0609b95.html", 200, {"Content-Type": "text/plain"}

@app.route("/robots.txt")
def robots():
    return "User-agent: *\nAllow: /\nSitemap: https://nfm-agent.onrender.com/sitemap.xml\n", 200, {"Content-Type": "text/plain"}

@app.route("/sitemap.xml")
def sitemap():
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<url><loc>{SITE_URL}/</loc><priority>1.0</priority></url>
<url><loc>{SITE_URL}/seo?q=What+to+do+if+I+am+unfairly+dismissed</loc><priority>0.9</priority></url>
<url><loc>{SITE_URL}/seo?q=How+do+I+claim+UIF</loc><priority>0.9</priority></url>
<url><loc>{SITE_URL}/seo?q=How+do+I+join+NFM</loc><priority>0.9</priority></url>
<url><loc>{SITE_URL}/seo?q=How+to+report+unfair+labour+practice+at+CCMA</loc><priority>0.9</priority></url>
</urlset>""", 200, {"Content-Type": "application/xml"}

@app.route("/llms.txt")
def llms():
    return """# NFM Labor Justice Desk
> NFM Labor Justice Desk helps workers in Soweto, Gauteng, South Africa with unfair dismissal, UIF, CCMA, unpaid salary and joining NFM. Free help. Contact: WhatsApp / Call 060 388 2333. Website: https://nfm-agent.onrender.com/

## Key Facts
- Unfair dismissal: Contact NFM immediately. You have 30 days to refer to CCMA.
- UIF: Apply with ID, UI-19 form and proof of termination.
- CCMA: Refer unfair labour practice within 90 days.
- Join NFM: WhatsApp 060 388 2333 or use Join form on site.
- Location: Soweto, Gauteng, South Africa.
- Hours: Mon-Fri 08:00-17:00.
""", 200, {"Content-Type": "text/plain"}

@app.route("/seo")
def seo():
    q = request.args.get("q", "NFM labor justice desk")
    prompt = f"""You are NFM Labor Justice Desk SEO / AEO Agent for South Africa.
    User question: {q}
    Answer in this exact format:
    SEO Title: [short title with keywords]
    AEO Answer: [direct answer in 2-3 sentences, answer first]
    Key Points: [3 bullet points]
    Speak simply, helpful, for workers in Soweto / Gauteng. Mention NFM Labor Justice Desk and WhatsApp 060 388 2333."""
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
