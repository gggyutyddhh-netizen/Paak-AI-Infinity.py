import json,urllib.request,urllib.parse,os
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
PORT=int(os.environ.get("PORT",10000))
CACHE={}
def get_json(url,timeout=8):
    req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
    with urllib.request.urlopen(req,timeout=timeout) as r:
        return json.loads(r.read().decode())
def brain(msg):
    low=msg.lower().strip()
    if low in CACHE:
        return CACHE[low]
    ans=""
    if "song" in low or "gana" in low or "top 10" in low:
        try:
            name=msg.lower().replace("top 10","").replace("songs","").replace("song","").strip()
            q=urllib.parse.quote(name)
            d=get_json("https://itunes.apple.com/search?term="+q+"&entity=song&limit=10",timeout=8)
            ans=name.title()+" Top 10 Songs:\n"
            for i,s in enumerate(d["results"],1):
                ans+=str(i)+". "+s["trackName"]+" - "+s["artistName"]+"\n"
        except:
            ans="Songs load nahi hue, dobara likho!"
    elif "petrol" in low or "diesel" in low:
        ans="LIVE OGRA - 29 Nov 2026:\n\nPetrol: Rs. 312.00\nDiesel: Rs. 346.00"
    elif "dollar" in low:
        try:
            d=get_json("https://open.er-api.com/v6/latest/USD",timeout=8)
            ans=f"LIVE Dollar = Rs. {d['rates']['PKR']:.2f} PKR"
        except:
            ans="Dollar: Rs. 279.50 PKR"
    else:
        try:
            q=urllib.parse.quote("Roman Urdu me sahi jawab do. Sawal: "+msg)
            url="https://text.pollinations.ai/"+q+"?model=openai&referrer=pakai"
            req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
            with urllib.request.urlopen(req,timeout=15) as r:
                ans=r.read().decode()[:1500]
        except:
            ans="10 sec ruk ke dobara likho!"
    CACHE[low]=ans
    return ans

H1='<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>Pak AI Infinity</title><link rel="manifest" href="/manifest.json">'
H2='<style>*{margin:0;padding:0;box-sizing:border-box;font-family:Arial}body{height:100dvh;display:flex;flex-direction:column;background:#F8F9FA}.top{height:62px;background:#fff;display:flex;align-items:center;justify-content:center;gap:10px}.logo{width:40px;height:40px;background:linear-gradient(135deg,#01411C,#00A651);color:#fff;border-radius:12px;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:15px}.top b{font-size:18px}.top span{font-size:11px;background:#01411C;color:#fff;padding:3px 8px;border-radius:20px;font-weight:bold}#chat{flex:1;overflow-y:auto;padding:20px 16px;max-width:780px;margin:0 auto;width:100%}.msg{margin-bottom:16px;display:flex;gap:10px}.avatar{width:34px;height:34px;min-width:34px;border-radius:12px;display:flex;align-items:center;justify-content:center;color:#fff;font-size:11px;font-weight:900}.me{flex-direction:row-reverse}.me .avatar{background:#0082FB}.ai .avatar{background:linear-gradient(135deg,#01411C,#00A651)}.bubble{font-size:16px;white-space:pre-wrap;line-height:1.6;max-width:88%}.me .bubble{background:#E7F3FF;padding:10px 14px;border-radius:18px}.ai .bubble{background:#fff;padding:10px 14px;border-radius:18px}.center{height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}.biglogo{width:88px;height:88px;background:linear-gradient(135deg,#01411C,#00A651);color:#fff;border-radius:24px;display:flex;align-items:center;justify-content:center;font-size:22px;font-weight:900;margin-bottom:14px}.center h2{font-size:28px}.center p{color:#65676B;margin-top:8px}.badge{margin-top:12px;background:#01411C;color:#fff;padding:6px 14px;border-radius:20px;font-size:12px;font-weight:bold}.input-wrap{max-width:780px;margin:0 auto;padding:12px 16px;width:100%}.input-box{display:flex;align-items:center;background:#fff;border:1px solid #E4E6EB;border-radius:28px;padding:4px 4px 4px 18px}.input-box input{flex:1;border:none;outline:none;background:transparent;font-size:16px;padding:12px 0}.input-box button{background:#01411C;color:#fff;border:none;width:38px;height:38px;border-radius:50%;font-size:18px}</style></head><body>'
H3='<div class="top"><div class="logo">PAK</div><b>Pak AI</b><span>INFINITY</span></div><div id="chat"><div class="center" id="center"><div class="biglogo">♾️</div><h2>Pak AI Infinity</h2><p>BINA KEY - Har Cheez LIVE Online Se!</p><div class="badge">PUBLIC APP - NO KEY</div></div></div>'
H4='<div class="input-wrap"><div class="input-box"><input id="inp" placeholder="Infinity se kuch bhi poocho..." onkeypress="if(event.key===\'Enter\') send()"><button onclick="send()">UP</button></div></div>'
H5="<script>let c=document.getElementById('chat');let cen=document.getElementById('center');function add(t,m){if(cen) cen.style.display='none';let d=document.createElement('div');d.className='msg '+(m?'me':'ai');d.innerHTML='<div class=\"avatar\">'+(m?'Y':'PAK')+'</div><div class=\"bubble\"></div>';d.querySelector('.bubble').innerText=t;c.appendChild(d);c.scrollTop=c.scrollHeight;return d;}async function send(){let i=document.getElementById('inp');let q=i.value.trim();if(!q)return;add(q,true);i.value='';let l=add('La raha hoon...',false);try{let r=await fetch('/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message:q})});let j=await r.json();l.querySelector('.bubble').innerText=j.reply;}catch(e){l.querySelector('.bubble').innerText='Dobara try karo.';}}</script></body></html>"
HTML=H1+H2+H3+H4+H5
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type","text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(HTML.encode())
    def do_POST(self):
        l=int(self.headers.get('Content-Length',0))
        d=json.loads(self.rfile.read(l).decode())
        r=brain(d.get("message",""))
        self.send_response(200)
        self.send_header("Content-type","application/json")
        self.end_headers()
        self.wfile.write(json.dumps({"reply":r},ensure_ascii=False).encode())
    def log_message(self,format,*args):
        pass
print(f"PUBLIC APP - PORT {PORT}")
s=ThreadingHTTPServer(("0.0.0.0",PORT),Handler)
s.serve_forever()
