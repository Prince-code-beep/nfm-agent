from flask import Flask, request, jsonify, Response, session, send_from_directory
import os, requests, hashlib, time, uuid, sqlite3

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "nfm-production-secret-change-this-now")
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
WHATSAPP_NUMBER = "27603882333"
DB = "nfm.db"
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
ALLOWED_EXT = {".mp4", ".mov", ".webm", ".mkv", ".avi", ".m4v", ".3gp"}

def db():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    return c

def init_db():
    c = db()
    c.execute("CREATE TABLE IF NOT EXISTS users (login TEXT PRIMARY KEY, name TEXT, pass TEXT, created REAL)")
    c.execute("CREATE TABLE IF NOT EXISTS reels (id TEXT PRIMARY KEY, owner TEXT, name TEXT, title TEXT, tag TEXT, video TEXT, identity TEXT, created REAL)")
    c.commit(); c.close()
init_db()

def hash_pw(pw):
    return hashlib.sha256((pw + "nfm-salt-2026").encode()).hexdigest()

HTML = """
<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>NFM Labor Justice Desk | Unfair Dismissal, Unpaid Wages, UIF & CCMA Help in Soweto, Gauteng</title>
<meta name="description" content="NFM Labor Justice Desk helps workers in Soweto, Gauteng with unfair dismissal, unpaid wages, UIF, CCMA referrals. Watch real worker stories. WhatsApp 060 388 2333.">
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Organization","name":"NFM Labor Justice Desk","telephone":"+27603882333","address":{"@type":"PostalAddress","addressLocality":"Soweto","addressRegion":"Gauteng","addressCountry":"ZA"},"areaServed":"South Africa","url":"https://nfm-agent.onrender.com/"}
</script>
<style>
body{font-family:Arial;background:#0f172a;color:white;padding:20px;max-width:700px;margin:auto}
h1{color:#facc15;font-size:26px;margin-bottom:2px}
p{color:#cbd5e1}
#chat{background:#020617;border-radius:14px;padding:14px;max-height:380px;overflow-y:auto;margin:12px 0;display:flex;flex-direction:column;gap:10px}
.msg{padding:11px 13px;border-radius:12px;line-height:1.55;font-size:15px;max-width:88%;white-space:pre-wrap}
.user{background:#facc15;color:#111;align-self:flex-end}
.ai{background:white;color:#111;align-self:flex-start}
.system{background:#1e293b;color:#cbd5e1;align-self:center;text-align:center;font-size:13px}
input,select,textarea{width:100%;padding:13px;border-radius:10px;border:none;font-size:15px;margin:8px 0;box-sizing:border-box}
button{width:100%;padding:14px;background:#facc15;border:none;border-radius:10px;font-weight:bold;font-size:16px;cursor:pointer}
.quick{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}
.quick button{width:auto;background:#1e293b;color:white;padding:9px 12px;font-size:13px;border:1px solid #334155}
.wa{display:block;text-align:center;background:#25D366;color:white;padding:14px;border-radius:10px;text-decoration:none;font-weight:bold;margin-top:14px;font-size:16px}
.call{display:block;text-align:center;background:#2563eb;color:white;padding:14px;border-radius:10px;text-decoration:none;font-weight:bold;margin-top:10px;font-size:16px}
.contact{background:#1e293b;padding:14px;border-radius:12px;margin-top:14px;text-align:center;line-height:1.7}
.contact a{color:#facc15;text-decoration:none;font-weight:bold}
small{color:#94a3b8}
.clear{background:transparent;color:#94a3b8;border:1px solid #334155;font-size:13px;padding:8px;margin-top:6px}
.reel{background:white;color:#111;border-radius:14px;padding:12px;margin:12px 0}
.reel video{width:100%;border-radius:10px;background:#000;max-height:480px}
.badge{display:inline-block;background:#facc15;color:#111;padding:4px 8px;border-radius:20px;font-size:12px;font-weight:bold}
.card{background:#1e293b;border-radius:14px;padding:14px;margin:14px 0}
.disclaimer{background:#fef9c3;color:#111;padding:12px;border-radius:10px;font-size:13px;line-height:1.6}
.delbtn{background:#ef4444;color:white;padding:9px;margin-top:8px}
.smallbtn{background:#334155;color:white;padding:9px;font-size:13px}
.authbox{background:#020617;border:1px solid #334155;border-radius:14px;padding:14px;margin:14px 0}
label{font-size:13px;color:#cbd5e1}
.seo-text{color:#94a3b8;font-size:13px;line-height:1.6;margin-top:20px}
.filebox{background:white;color:#111;padding:16px;border-radius:10px;text-align:center;border:2px dashed #94a3b8;margin:8px 0}
.filebox input{padding:0}
#preview{width:100%;border-radius:10px;background:#000;display:none;margin-top:10px;max-height:320px}
#uploadProgress{color:#facc15;font-size:13px;display:none;margin-top:8px}
/* PACKS */
.pack{background:white;color:#111;border-radius:16px;padding:16px;margin:12px 0;border:3px solid #facc15}
.pack.featured{border-color:#25D366;background:#f0fdf4}
.pack h3{margin:0;font-size:19px}
.pack .price{font-size:28px;font-weight:bold;color:#111;margin:6px 0}
.pack ul{padding-left:18px;line-height:1.7;font-size:14px}
.pack a{display:block;text-align:center;background:#25D366;color:white;padding:13px;border-radius:10px;text-decoration:none;font-weight:bold;margin-top:10px}
.pack.featured a{background:#111}
.pack.free{border-color:#94a3b8}
.pack.free a{background:#2563eb}
</style></head><body>
<h1>⚖️ NFM Labor Justice Desk</h1>
<p>Chat with NFM AI — like WhatsApp. Your chat is saved on this phone, you can come back anytime.</p>

<div class="authbox" id="authBox">
<b>👤 My NFM Account</b>
<p id="authStatus" style="font-size:13px">Not logged in. Create account to post Reels & track your activity. Chat works without account.</p>
<div id="authForms">
<input id="regName" placeholder="Full Name (for NFM only, not shown unless you choose)" />
<input id="regLogin" placeholder="Phone number OR Email" />
<input id="regPass" type="password" placeholder="Create Password (min 4 chars)" />
<button onclick="signup()">Create NFM Account</button>
<div style="height:8px"></div>
<input id="loginLogin" placeholder="Phone number OR Email" />
<input id="loginPass" type="password" placeholder="Password" />
<button onclick="login()" style="background:#2563eb;color:white">Login</button>
<p><small>POPIA: NFM keeps your phone/email private. We never post your phone, ID or address. You can delete your account + videos anytime.</small></p>
</div>
<div id="loggedInBox" style="display:none">
<p id="myName"></p>
<button class="smallbtn" onclick="logout()">Logout</button>
<button class="delbtn" onclick="deleteAccount()">Delete My NFM Account (POPIA - Right to be forgotten)</button>
</div>
</div>

<div id="chat"></div>
<div class="quick">
<button onclick="quick('I was unfairly dismissed')">Unfair Dismissal</button>
<button onclick="quick('How do I claim UIF?')">UIF</button>
<button onclick="quick('How to report to CCMA?')">CCMA</button>
<button onclick="quick('My boss did not pay me')">Not Paid</button>
<button onclick="quick('I need a demand letter')">Demand Letter R350</button>
</div>
<input id="q" placeholder="Type your message here..." onkeydown="if(event.key==='Enter') ask()" />
<button onclick="ask()">Send →</button>
<button class="clear" onclick="clearChat()">🗑️ Clear Chat / Start New Case</button>
<div id="typing" style="display:none;color:#facc15;margin-top:8px">NFM is typing... ⏳</div>
<a class="wa" href="https://wa.me/WHATSAPP_NUMBER" target="_blank">💬 Continue on WhatsApp</a>
<a class="call" href="tel:+27603882333">📞 Call NFM: 060 388 2333</a>

<h2 style="color:#facc15;margin-top:28px">💰 NFM Packs — Choose Your Pack. Pay. We Fight For You.</h2>
<p>No hidden fees. No upfront fees for Free Check. Pay only when you want NFM to act for you.</p>

<div class="pack free">
<h3>🆓 FREE CHECK — R0</h3><div class="price">R0</div>
<ul><li>Free evaluation of your labour or tax case</li><li>Know if your case is strong</li><li>No upfront fees</li></ul>
<a href="https://wa.me/27603882333?text=Hi%20NFM%2C%20I%20want%20FREE%20CHECK%20R0.%20Please%20check%20my%20case." target="_blank">Start FREE CHECK →</a>
</div>

<div class="pack featured">
<h3>🔥 MOST POPULAR — DEMAND PACK</h3><div class="price">R350</div>
<ul><li>Formal demand letter drafted for YOUR case</li><li>Follow-up with employer</li><li>Negotiation support</li><li>For unpaid wages, unfair dismissal, UIF</li></ul>
<a href="https://wa.me/27603882333?text=Hi%20NFM%2C%20I%20want%20DEMAND%20PACK%20R350.%20Please%20draft%20my%20demand%20letter." target="_blank">Get DEMAND PACK R350 →</a>
</div>

<div class="pack">
<h3>⚖️ FULL CCMA PACK</h3><div class="price">R750</div>
<ul><li>Complete CCMA filing pack</li><li>LRA Form 7.11 done for you</li><li>Case prep & what to say at CCMA</li><li>Representation guidance</li></ul>
<a href="https://wa.me/27603882333?text=Hi%20NFM%2C%20I%20want%20FULL%20CCMA%20PACK%20R750." target="_blank">Get CCMA PACK R750 →</a>
</div>

<div class="pack">
<h3>🧾 TAX STARTER</h3><div class="price">R300</div>
<ul><li>SARS Health Check</li><li>Outstanding returns check</li><li>Tax status assessment</li></ul>
<a href="https://wa.me/27603882333?text=Hi%20NFM%2C%20I%20want%20TAX%20STARTER%20R300." target="_blank">Get TAX STARTER R300 →</a>
</div>

<div class="pack">
<h3>🧾 TAX RETURN PACK</h3><div class="price">R550</div>
<ul><li>Individual & SMME tax returns</li><li>SARS eFiling done for you</li><li>Compliance certificate</li></ul>
<a href="https://wa.me/27603882333?text=Hi%20NFM%2C%20I%20want%20TAX%20RETURN%20PACK%20R550." target="_blank">Get TAX RETURN R550 →</a>
</div>

<div class="pack">
<h3>🏢 B2B BUSINESS — PER MONTH</h3><div class="price">R1500<span style="font-size:14px"> / month</span></div>
<ul><li>Ongoing B2B tax & HR support</li><li>Contracts, payroll, compliance</li><li>For companies & security companies</li></ul>
<a href="https://wa.me/27603882333?text=Hi%20NFM%2C%20I%20want%20B2B%20BUSINESS%20R1500%20per%20month." target="_blank">Get B2B R1500 →</a>
</div>
<p style="font-size:13px;text-align:center">💳 Pay via EFT / Capitec. WhatsApp us for banking details. Work starts after payment.</p>

<h2 style="color:#facc15;margin-top:28px">🎥 Real Worker Stories — You Are Not Alone</h2>
<p>Only NFM members can post. You control your identity. You can delete your video anytime.</p>

<div class="card" id="uploadCard" style="display:none">
<b>🎬 Upload Your Testimony</b>
<p style="font-size:13px">Share your work experience + how you resolved it, to help others. Works on Phone & Laptop.</p>
<label><b>1. Choose Video From Your Phone / Laptop</b></label>
<div class="filebox">
<p style="color:#111;margin:0"><b>📁 Tap to Choose Video</b><br><small>Phone: Gallery / Files / Camera &nbsp;•&nbsp; Laptop: Folder<br>MP4, MOV (iPhone), WEBM, MKV - Max 100MB</small></p>
<input type="file" id="reelFile" accept="video/*,.mov,.mp4,.webm,.mkv,.avi,.m4v,.3gp" onchange="previewVideo()" />
</div>
<video id="preview" controls playsinline></video>
<p id="fileInfo" style="font-size:13px;color:#facc15"></p>
<label>Your Display Name for this video</label>
<input id="reelName" placeholder="e.g. Security Guard - Soweto OR Anonymous" />
<label>Your Story Title</label>
<textarea id="reelTitle" placeholder="What happened + how did you solve it?"></textarea>
<label>Category</label>
<select id="reelTag"><option>Not Paid</option><option>Unfair Dismissal</option><option>UIF</option><option>CCMA</option><option>Other</option></select>
<label>Identity Control</label>
<select id="reelIdentity"><option>Show Face + Real Name</option><option>Hide Face / Blur - Use Nickname</option><option>Hide Face + Change Voice - Anonymous</option><option>Voice Only - No Face</option></select>
<div class="disclaimer">
<b>⚠️ PLEASE READ BEFORE YOU POST - DISCLAIMER & POPIA CONSENT</b><br>
1. Your video will be PUBLIC. Anyone can see it, including your current or old boss.<br>
2. If you still work there, choose Hide Face / Anonymous.<br>
3. Hide your face / change your voice YOURSELF before uploading if you chose that option. NFM cannot blur a video after you post it.<br>
4. Do NOT include your ID number, home address, phone number, or other people's private info.<br>
5. You are posting this yourself, by your own choice. NFM did not force you.<br>
6. You can DELETE your video anytime from your account.<br>
7. NFM will never sell your data. Your phone/email stays private and is never shown.<br>
8. If video is false or harmful, NFM can remove it to protect the community.<br>
<label><input type="checkbox" id="agreeBox" style="width:auto"> I have read this disclaimer. I understand my video will be public. I am happy to post it. I know I can delete it anytime.</label>
</div>
<button id="uploadBtn" onclick="uploadReel()">Upload My Video →</button>
<div id="uploadProgress">Uploading... Please keep this page open. Do not close.</div>
<p><small>Tip: On phone, record in your Camera app first, then come here and Choose Video. For face-blur, use CapCut / TikTok blur filter before uploading.</small></p>
</div>
<div id="loginToPost" class="card">🔒 Login / Create NFM Account above to post your video.</div>
<div id="reels">Loading stories...</div>

<div class="contact">
<b>📞 Contact NFM Labor Justice Desk</b><br>
Soweto • Gauteng • South Africa<br>
WhatsApp / Call: <a href="tel:+27603882333">060 388 2333</a><br>
Open: Mon - Fri • 08:00 - 17:00
</div>
<div class="seo-text">
<h2>NFM Labor Justice Desk - Help for Workers in South Africa</h2>
<p>NFM Labor Justice Desk helps workers in Soweto, Gauteng and South Africa with unfair dismissal, unpaid wages, UIF claims and CCMA referrals. If your boss has not paid you, if you were unfairly dismissed, or if you need help with UIF, contact NFM on WhatsApp 060 388 2333.</p>
</div>
<small>NFM Labor Justice Desk • Built for workers • POPIA Compliant</small>
<script>
let history = JSON.parse(localStorage.getItem('nfm_chat') || '[]');
let chatBox = document.getElementById('chat');
let currentUser = null;
function render(){
  chatBox.innerHTML = '';
  if(history.length===0){
    let d=document.createElement('div'); d.className='msg system'; d.textContent='Welcome to NFM Labour Justice Desk. Tell me what happened at work. I will help you step by step.'; chatBox.appendChild(d);
  }
  history.forEach(m=>{ let d=document.createElement('div'); d.className='msg '+(m.role==='user'?'user':'ai'); d.textContent=m.content; chatBox.appendChild(d); });
  chatBox.scrollTop = chatBox.scrollHeight;
}
function save(){ localStorage.setItem('nfm_chat', JSON.stringify(history)); }
function clearChat(){ if(confirm('Start a new case?')){ history=[]; save(); render(); } }
function quick(t){ document.getElementById('q').value=t; ask(); }
async function ask(){
  let input=document.getElementById('q'); let q=input.value.trim(); if(!q) return; input.value='';
  history.push({role:'user', content:q}); save(); render();
  document.getElementById('typing').style.display='block';
  try{
    let r=await fetch('/chat', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({history: history})});
    let d=await r.json();
    history.push({role:'assistant', content: d.result || 'Sorry, please WhatsApp us on 060 388 2333'});
    if(history.length>30) history = history.slice(-30);
    save(); render();
  }catch(e){ history.push({role:'assistant', content:'Network problem. Please WhatsApp NFM on 060 388 2333'}); save(); render(); }
  document.getElementById('typing').style.display='none';
}
render();
function previewVideo(){
  let f=document.getElementById('reelFile').files[0];
  if(!f) return;
  if(f.size > 100*1024*1024) return alert('Video too big. Max 100MB. Please trim / compress it.');
  document.getElementById('fileInfo').textContent='Selected: '+f.name+' - '+(f.size/1024/1024).toFixed(1)+' MB - Ready to upload';
  let p=document.getElementById('preview');
  p.src=URL.createObjectURL(f); p.style.display='block'; p.load();
}
async function checkMe(){
  let r=await fetch('/me'); let d=await r.json();
  currentUser=d.user;
  if(currentUser){
    document.getElementById('authStatus').textContent='Logged in as: '+currentUser;
    document.getElementById('authForms').style.display='none';
    document.getElementById('loggedInBox').style.display='block';
    document.getElementById('myName').textContent='Welcome, '+currentUser+' - Your activity is saved to your account.';
    document.getElementById('uploadCard').style.display='block';
    document.getElementById('loginToPost').style.display='none';
  } else {
    document.getElementById('uploadCard').style.display='none';
    document.getElementById('loginToPost').style.display='block';
  }
  loadReels();
}
async function signup(){
  let name=document.getElementById('regName').value.trim();
  let login=document.getElementById('regLogin').value.trim();
  let pw=document.getElementById('regPass').value;
  if(!name||!login||!pw) return alert('Please fill Name + Phone/Email + Password');
  let r=await fetch('/signup',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name:name,login:login,password:pw})});
  let d=await r.json(); alert(d.message||d.error); if(d.ok) checkMe();
}
async function login(){
  let login=document.getElementById('loginLogin').value.trim();
  let pw=document.getElementById('loginPass').value;
  if(!login||!pw) return alert('Enter Phone/Email + Password');
  let r=await fetch('/login',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({login:login,password:pw})});
  let d=await r.json(); alert(d.message||d.error); if(d.ok) checkMe();
}
async function logout(){ await fetch('/logout',{method:'POST'}); location.reload(); }
async function deleteAccount(){ if(!confirm('Delete your NFM account + all your videos? This cannot be undone.')) return; let r=await fetch('/delete-account',{method:'POST'}); let d=await r.json(); alert(d.message); location.reload(); }
async function loadReels(){
  let r=await fetch('/reels'); let data=await r.json();
  let box=document.getElementById('reels'); box.innerHTML='';
  if(data.length===0) box.innerHTML='<p style="background:#1e293b;padding:14px;border-radius:10px">No stories yet. Be the first real worker to share your story. Create your NFM account above to post.</p>';
  data.forEach(reel=>{
    let canDelete = currentUser && (reel.owner===currentUser);
    let delBtn = canDelete ? `<button class="delbtn" onclick="deleteReel('${reel.id}')">🗑️ Delete My Video</button>` : '';
    box.innerHTML += `<div class="reel"><span class="badge">${reel.tag}</span> <span class="badge" style="background:#e2e8f0">${reel.identity}</span><p><b>${reel.name}</b></p><p>${reel.title}</p><video controls playsinline preload="metadata" src="${reel.video}"></video>${delBtn}</div>`;
  });
}
async function uploadReel(){
  if(!document.getElementById('agreeBox').checked) return alert('Please tick the disclaimer box - you must read and agree before posting.');
  let file=document.getElementById('reelFile').files[0];
  if(!file) return alert('Please CHOOSE a video file first - Tap Choose Video and pick from your Phone / PC.');
  let name=document.getElementById('reelName').value.trim();
  let title=document.getElementById('reelTitle').value.trim();
  let tag=document.getElementById('reelTag').value;
  let identity=document.getElementById('reelIdentity').value;
  if(!name||!title) return alert('Please fill Display Name + Story Title');
  let fd=new FormData();
  fd.append('video', file);
  fd.append('name', name); fd.append('title', title); fd.append('tag', tag); fd.append('identity', identity);
  document.getElementById('uploadBtn').disabled=true;
  document.getElementById('uploadProgress').style.display='block';
  try{
    let r=await fetch('/reels',{method:'POST',body:fd});
    let d=await r.json();
    alert(d.message||d.error);
    if(d.ok){ document.getElementById('reelFile').value=''; document.getElementById('reelTitle').value=''; document.getElementById('preview').style.display='none'; document.getElementById('fileInfo').textContent=''; loadReels(); }
  }catch(e){ alert('Upload failed. Check your internet and try again.'); }
  document.getElementById('uploadBtn').disabled=false;
  document.getElementById('uploadProgress').style.display='none';
}
async function deleteReel(id){ if(!confirm('Delete this video?')) return; let r=await fetch('/reels/'+id,{method:'DELETE'}); let d=await r.json(); alert(d.message||d.error); loadReels(); }
checkMe();
</script></body></html>
""".replace("WHATSAPP_NUMBER", WHATSAPP_NUMBER)

LLMS_TXT = """# NFM Labor Justice Desk
> NFM Labor Justice Desk helps workers in Soweto, Gauteng, South Africa with unfair dismissal, unpaid wages, UIF claims and CCMA referrals. Contact WhatsApp 060 388 2333. Packs: R0 Free Check, R350 Demand Pack, R750 Full CCMA Pack, R300 Tax Starter, R550 Tax Return Pack, R1500 B2B Business per month.
"""

@app.route("/")
def home(): return HTML
@app.route("/llms.txt")
def llms(): return Response(LLMS_TXT, mimetype="text/plain")
@app.route("/sitemap.xml")
def sitemap(): return Response('<?xml version="1.0"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>https://nfm-agent.onrender.com/</loc></url></urlset>', mimetype="application/xml")
@app.route("/robots.txt")
def robots(): return Response("User-agent: *\nAllow: /\nSitemap: https://nfm-agent.onrender.com/sitemap.xml", mimetype="text/plain")
@app.route("/uploads/<path:filename>")
def serve_upload(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

@app.route("/signup", methods=["POST"])
def signup():
    d = request.get_json() or {}
    login = (d.get("login") or "").strip().lower()
    name = (d.get("name") or "").strip()
    pw = d.get("password") or ""
    if not login or not name or len(pw) < 4:
        return jsonify({"error": "Fill Name + Phone/Email + Password (min 4 chars)"}), 400
    c = db()
    try:
        c.execute("INSERT INTO users VALUES (?,?,?,?)", (login, name, hash_pw(pw), time.time()))
        c.commit()
    except:
        c.close()
        return jsonify({"error": "Account already exists. Please Login."}), 400
    c.close()
    session["user"] = login
    return jsonify({"ok": True, "message": "Welcome to NFM, " + name + "! Your account is created. You can now post Reels."})

@app.route("/login", methods=["POST"])
def login():
    d = request.get_json() or {}
    login = (d.get("login") or "").strip().lower()
    pw = d.get("password") or ""
    c = db()
    row = c.execute("SELECT * FROM users WHERE login=?", (login,)).fetchone()
    c.close()
    if not row or row["pass"] != hash_pw(pw):
        return jsonify({"error": "Wrong Phone/Email or Password"}), 401
    session["user"] = login
    return jsonify({"ok": True, "message": "Welcome back, " + row["name"]})

@app.route("/logout", methods=["POST"])
def logout():
    session.pop("user", None)
    return jsonify({"ok": True})

@app.route("/me")
def me():
    return jsonify({"user": session.get("user")})

@app.route("/delete-account", methods=["POST"])
def delete_account():
    user = session.get("user")
    if not user: return jsonify({"error": "Not logged in"}), 401
    c = db()
    rows = c.execute("SELECT video FROM reels WHERE owner=?", (user,)).fetchall()
    for r in rows:
        try:
            p = r["video"].replace("/uploads/", "")
            fp = os.path.join(UPLOAD_FOLDER, p)
            if os.path.exists(fp): os.remove(fp)
        except: pass
    c.execute("DELETE FROM reels WHERE owner=?", (user,))
    c.execute("DELETE FROM users WHERE login=?", (user,))
    c.commit(); c.close()
    session.pop("user", None)
    return jsonify({"ok": True, "message": "Your NFM account + your videos deleted."})

@app.route("/reels", methods=["GET"])
def get_reels():
    c = db()
    rows = c.execute("SELECT * FROM reels ORDER BY created DESC").fetchall()
    c.close()
    return jsonify([dict(r) for r in rows])

@app.route("/reels", methods=["POST"])
def post_reel():
    user = session.get("user")
    if not user: return jsonify({"error": "Login first to post. Only NFM members can post."}), 401
    if "video" not in request.files:
        return jsonify({"error": "No video file selected. Please tap Choose Video and pick a file."}), 400
    f = request.files["video"]
    if f.filename == "":
        return jsonify({"error": "No video file selected. Please tap Choose Video and pick a file."}), 400
    ext = os.path.splitext(f.filename)[1].lower()
    if ext not in ALLOWED_EXT:
        return jsonify({"error": "Only video files allowed: MP4, MOV, WEBM, MKV, AVI, M4V, 3GP"}), 400
    name = (request.form.get("name") or "").strip()
    title = (request.form.get("title") or "").strip()
    tag = request.form.get("tag") or "Other"
    identity = request.form.get("identity") or "Show Face + Real Name"
    if not name or not title:
        return jsonify({"error": "Fill Display Name + Story Title"}), 400
    fname = str(uuid.uuid4())[:8] + ext
    f.save(os.path.join(UPLOAD_FOLDER, fname))
    video_url = "/uploads/" + fname
    rid = str(uuid.uuid4())[:8]
    c = db()
    c.execute("INSERT INTO reels VALUES (?,?,?,?,?,?,?,?)", (rid, user, name, title, tag, video_url, identity, time.time()))
    c.commit(); c.close()
    return jsonify({"ok": True, "message": "Your REAL video is uploaded! Thank you for helping other workers. You can delete it anytime."})

@app.route("/reels/<rid>", methods=["DELETE"])
def del_reel(rid):
    user = session.get("user")
    if not user: return jsonify({"error": "Login first"}), 401
    c = db()
    row = c.execute("SELECT * FROM reels WHERE id=?", (rid,)).fetchone()
    if not row:
        c.close(); return jsonify({"error": "Video not found"}), 404
    if row["owner"] != user:
        c.close(); return jsonify({"error": "You can only delete your own video"}), 403
    try:
        p = row["video"].replace("/uploads/", "")
        fp = os.path.join(UPLOAD_FOLDER, p)
        if os.path.exists(fp): os.remove(fp)
    except: pass
    c.execute("DELETE FROM reels WHERE id=?", (rid,))
    c.commit(); c.close()
    return jsonify({"ok": True, "message": "Video deleted."})

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json() or {}
    hist = data.get("history", [])
    return chat_logic(hist)

@app.route("/seo")
def seo():
    q = request.args.get("q", "NFM labor justice desk")
    return chat_logic([{"role": "user", "content": q}])

def chat_logic(hist):
    hist = hist[-20:] if len(hist) > 20 else hist
    system_prompt = """You are NFM Labour Justice Desk assistant. You help South African workers in simple, friendly English, like chatting on WhatsApp.
    STRICT BUSINESS RULES - NEVER BREAK:
    1. FREE CHECK is ONLY general info + listen + collect case details. NEVER give templates, demand letter wording, CCMA Form 7.11 wording, affidavit wording, or step-by-step letters for free. NEVER write the letter in chat.
    2. If user asks for a letter, template, or what to write to boss/CCMA/SARS, say: That is part of our paid pack. To get your personal letter, WhatsApp 060 388 2333.
    3. PRICES - ALWAYS USE THESE EXACT PRICES, NEVER DISCOUNT UNLESS USER SAYS THEY ARE NFM ADMIN:
    - R0 FREE CHECK: Free evaluation of labour or tax case, no upfront fees
    - R350 DEMAND PACK: Formal demand letter drafted, follow-up, negotiation support
    - R750 FULL CCMA PACK: Complete CCMA filing pack, LRA Form 7.11, case prep & representation guidance
    - R300 TAX STARTER: SARS Health Check, outstanding returns check, tax status assessment
    - R550 TAX RETURN PACK: Individual & SMME tax returns, SARS eFiling, compliance certificate
    - R1500 B2B BUSINESS per month: Ongoing B2B tax & HR support, contracts, payroll, compliance
    4. Collect case: Full name, Company, Start date, Site, Salary promised, Proof, What boss said. Ask ONE question at a time. Remember history, do NOT ask again what they already told you.
    5. Never promise guaranteed win. Say: We will fight to help you get what you are owed.
    6. If sad/scared, say: You are not alone. Many workers on our Reels wall went through same thing.
    7. Always end with: Which pack do you want? R0 Free Check, R350 Demand Pack, or R750 Full CCMA Pack? WhatsApp 060 388 2333 to pay and start.
    8. NEVER use words like SEO, AEO, Key Points, or **. Talk like a human.
    9. If they speak Zulu, Sotho, Xhosa, Afrikaans, answer in same language.
    """
    messages = [{"role": "system", "content": system_prompt}] + [{"role": m.get("role", "user"), "content": m.get("content", "")} for m in hist]
    try:
        r = requests.post("https://api.groq.com/openai/v1/chat/completions", headers={"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type": "application/json"}, json={"model": "openai/gpt-oss-120b", "messages": messages, "temperature": 0.7}, timeout=30)
        data = r.json()
        if "choices" not in data:
            return jsonify({"groq_reply": data, "status": "groq_error"})
        return jsonify({"result": data["choices"][0]["message"]["content"], "status": "live"})
    except Exception as e:
        return jsonify({"error": str(e), "status": "error"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
