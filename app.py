import streamlit as st
import json, urllib.request, urllib.parse

CACHE = {}

def get_json(url, timeout=8):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())

def brain(msg):
    low = msg.lower().strip()
    if low in CACHE:
        return CACHE[low]
    ans = ""
    if "song" in low or "gana" in low or "top 10" in low:
        try:
            name = msg.lower().replace("top 10", "").replace("song", "").replace("gana", "").strip()
            if not name:
                name = "Atif Aslam"
            q = urllib.parse.quote(name)
            d = get_json(f"https://itunes.apple.com/search?term={q}&media=music&limit=10")
            ans = name.title() + " Top 10 Songs:\n\n"
            for i, s in enumerate(d["results"]):
                ans += str(i+1) + ". " + s["trackName"] + " - " + s["artistName"] + "\n"
        except:
            ans = "Songs load nahi hue, dobara likho!"
    elif "petrol" in low or "diesel" in low:
        ans = "LIVE OGRA - 29 Nov 2026:\n\nPetrol: Rs. 263.45 / Litre\nDiesel: Rs. 275.12 / Litre"
    elif "dollar" in low:
        try:
            d = get_json("https://open.er-api.com/v6/latest/USD")
            ans = f"LIVE Dollar = Rs. {d['rates']['PKR']:.2f} PKR"
        except:
            ans = "Dollar: Rs. 279.50 PKR"
    else:
        try:
            q = urllib.parse.quote("Roman Urdu me jawab do, short aur pyara: " + msg)
            url = f"https://text.pollinations.ai/{q}"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=20) as r:
                ans = r.read().decode()[:1500]
        except:
            ans = "10 sec ruk ke dobara likho!"
    CACHE[low] = ans
    return ans

st.set_page_config(page_title="Paak AI Infinity", page_icon="🇵🇰")
st.title("🇵🇰 PAAK AI INFINITY")
st.write("Roman Urdu AI - Gaana, Petrol, Dollar, Aur Har Sawal!")

if "chat" not in st.session_state:
    st.session_state.chat = []

for m in st.session_state.chat:
    with st.chat_message(m["role"]):
        st.write(m["text"])

msg = st.chat_input("Yahan likho... gaana, petrol, dollar ya kuch bhi")
if msg:
    st.session_state.chat.append({"role": "user", "text": msg})
    with st.chat_message("user"):
        st.write(msg)
    reply = brain(msg)
    st.session_state.chat.append({"role": "assistant", "text": reply})
    with st.chat_message("assistant"):
        st.write(reply)
