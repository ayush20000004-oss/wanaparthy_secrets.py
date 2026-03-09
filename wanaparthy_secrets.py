import streamlit as st
import pandas as pd
import os
import time
import datetime
import json

# -------------------------------
# CONFIG
# -------------------------------
st.set_page_config(page_title="SraAyu 💗", page_icon="💗", layout="centered")

USERNAME = "SraAyu"
PASSWORD = "24022908"
DATA_FILE = "wanaparthy_secrets.csv"

# -------------------------------
# SESSION STATE
# -------------------------------
defaults = {
    "slide": 1,
    "history_unlock": False,
    "form_data": {},
    "login_attempts": 0,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# -------------------------------
# GLOBAL STYLES — Deep Romantic Theme
# -------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Lato:wght@300;400;700&display=swap');

:root {
  --rose:      #e8234a;
  --blush:     #f7a8b8;
  --deep:      #1a0510;
  --wine:      #6b1a2e;
  --gold:      #f0c060;
  --soft-bg:   #2a0a18;
  --card-bg:   rgba(255,255,255,0.06);
  --text:      #fde8ef;
}

html, body, [data-testid="stAppViewContainer"] {
  background: linear-gradient(135deg, #0d0208 0%, #1a0510 40%, #2e0a1a 100%) !important;
  font-family: 'Lato', sans-serif;
  color: var(--text);
}

[data-testid="stHeader"] { background: transparent !important; }
[data-testid="stSidebar"] { display: none; }
[data-testid="stToolbar"] { display: none; }

/* Animated floating hearts background */
.hearts-bg {
  position: fixed; top: 0; left: 0; width: 100%; height: 100%;
  pointer-events: none; z-index: 0; overflow: hidden;
}
.heart {
  position: absolute; font-size: 1.2rem; opacity: 0;
  animation: floatHeart 8s infinite ease-in;
}
@keyframes floatHeart {
  0%   { opacity: 0; transform: translateY(100vh) scale(0.5); }
  10%  { opacity: 0.6; }
  90%  { opacity: 0.2; }
  100% { opacity: 0; transform: translateY(-10vh) scale(1.2); }
}

/* Cards */
.slide-card {
  background: var(--card-bg);
  backdrop-filter: blur(14px);
  border: 1px solid rgba(232,35,74,0.3);
  border-radius: 20px;
  padding: 2.5rem 2rem;
  margin: 1rem 0;
  box-shadow: 0 8px 40px rgba(232,35,74,0.15), inset 0 1px 0 rgba(255,255,255,0.08);
  animation: fadeSlideIn 0.6s ease both;
}
@keyframes fadeSlideIn {
  from { opacity: 0; transform: translateY(24px); }
  to   { opacity: 1; transform: translateY(0); }
}

/* Titles */
h1, h2, h3 {
  font-family: 'Playfair Display', serif !important;
  color: var(--blush) !important;
}
.page-title {
  font-family: 'Playfair Display', serif;
  font-size: 2.4rem;
  color: var(--blush);
  text-align: center;
  text-shadow: 0 0 30px rgba(247,168,184,0.5);
  margin-bottom: 0.3rem;
}
.page-subtitle {
  font-family: 'Lato', sans-serif;
  font-size: 0.95rem;
  color: rgba(253,232,239,0.6);
  text-align: center;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  margin-bottom: 2rem;
}
.divider {
  height: 1px;
  background: linear-gradient(90deg, transparent, var(--rose), transparent);
  margin: 1.5rem 0;
}
.quote-box {
  border-left: 3px solid var(--rose);
  padding: 0.8rem 1.2rem;
  margin: 1.5rem 0;
  background: rgba(232,35,74,0.08);
  border-radius: 0 12px 12px 0;
  font-family: 'Playfair Display', serif;
  font-style: italic;
  color: var(--blush);
  font-size: 1.05rem;
}
.gold-text {
  color: var(--gold);
  font-weight: 700;
}
.progress-bar-wrap {
  display: flex; gap: 6px; justify-content: center; margin-bottom: 2rem;
}
.progress-dot {
  width: 10px; height: 10px; border-radius: 50%;
  background: rgba(255,255,255,0.15);
  transition: all 0.3s;
}
.progress-dot.active {
  background: var(--rose);
  box-shadow: 0 0 8px var(--rose);
}
.progress-dot.done {
  background: var(--blush);
}

/* Inputs */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea,
.stSelectbox > div > div > div {
  background: rgba(255,255,255,0.92) !important;
  border: 1px solid rgba(232,35,74,0.4) !important;
  border-radius: 10px !important;
  color: #1a0510 !important;
  font-family: 'Lato', sans-serif !important;
}
.stTextInput > div > div > input::placeholder,
.stTextArea > div > div > textarea::placeholder {
  color: #888 !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
  border-color: var(--rose) !important;
  box-shadow: 0 0 12px rgba(232,35,74,0.3) !important;
}
label, .stSelectbox label, .stTextArea label, .stTextInput label {
  color: var(--blush) !important;
  font-family: 'Lato', sans-serif !important;
  font-size: 0.9rem !important;
  letter-spacing: 0.05em !important;
}

/* Buttons */
.stButton > button {
  background: linear-gradient(135deg, var(--wine), var(--rose)) !important;
  color: white !important;
  border: none !important;
  border-radius: 50px !important;
  padding: 0.6rem 2rem !important;
  font-family: 'Lato', sans-serif !important;
  font-weight: 700 !important;
  letter-spacing: 0.08em !important;
  transition: all 0.3s !important;
  box-shadow: 0 4px 20px rgba(232,35,74,0.35) !important;
}
.stButton > button:hover {
  transform: translateY(-2px) !important;
  box-shadow: 0 8px 30px rgba(232,35,74,0.55) !important;
}

/* Slider */
.stSlider > div > div > div > div {
  background: var(--rose) !important;
}

/* Dataframe */
.stDataFrame { border-radius: 12px; overflow: hidden; }

/* Metric cards */
.metric-row { display: flex; gap: 1rem; margin: 1rem 0; flex-wrap: wrap; }
.metric-card {
  flex: 1; min-width: 100px;
  background: rgba(255,255,255,0.05);
  border: 1px solid rgba(232,35,74,0.25);
  border-radius: 14px;
  padding: 1rem;
  text-align: center;
}
.metric-val { font-size: 2rem; color: var(--gold); font-family:'Playfair Display',serif; }
.metric-lbl { font-size: 0.75rem; color: rgba(253,232,239,0.55); text-transform: uppercase; letter-spacing: 0.1em; }

/* Warning / error */
.stAlert { border-radius: 10px !important; }

/* Page slide entrance */
.main > div { position: relative; z-index: 1; }
</style>

<!-- Floating hearts -->
<div class="hearts-bg">
  <span class="heart" style="left:5%;animation-delay:0s">💗</span>
  <span class="heart" style="left:15%;animation-delay:1.5s">🌹</span>
  <span class="heart" style="left:28%;animation-delay:3s">💗</span>
  <span class="heart" style="left:42%;animation-delay:0.8s">✨</span>
  <span class="heart" style="left:58%;animation-delay:2.2s">💗</span>
  <span class="heart" style="left:70%;animation-delay:4s">🌹</span>
  <span class="heart" style="left:82%;animation-delay:1s">💗</span>
  <span class="heart" style="left:92%;animation-delay:3.5s">✨</span>
</div>
""", unsafe_allow_html=True)

# -------------------------------
# HELPERS
# -------------------------------
def progress_dots(current, total=9):
    dots = ""
    for i in range(1, total + 1):
        cls = "active" if i == current else ("done" if i < current else "")
        dots += f'<div class="progress-dot {cls}"></div>'
    st.markdown(f'<div class="progress-bar-wrap">{dots}</div>', unsafe_allow_html=True)

def card_open():
    st.markdown('<div class="slide-card">', unsafe_allow_html=True)

def card_close():
    st.markdown('</div>', unsafe_allow_html=True)

def divider():
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

def ensure_csv():
    if not os.path.exists(DATA_FILE):
        pd.DataFrame(columns=[
            "Timestamp", "Title", "Grievance", "Mood", "Severity",
            "Her Reply", "BlockAgain", "Day", "Remembered", "Need",
            "MessageToAyush", "LambadiWord"
        ]).to_csv(DATA_FILE, index=False)

ensure_csv()

QUOTES = [
    "Distance means nothing when someone means everything.",
    "I carry your heart with me, I carry it in my heart.",
    "You are my today and all of my tomorrows.",
    "In all the world, there is no heart for me like yours.",
    "You make me believe in forever.",
]
import random
daily_quote = QUOTES[datetime.datetime.now().day % len(QUOTES)]

# ================================
# SLIDE 1 — LOGIN
# ================================
if st.session_state.slide == 1:
    progress_dots(1)
    card_open()
    st.markdown('<p class="page-title">💗 SraAyu</p>', unsafe_allow_html=True)
    st.markdown('<p class="page-subtitle">Your private sanctuary with Ayush</p>', unsafe_allow_html=True)
    divider()
    st.markdown(f'<div class="quote-box">"{daily_quote}"</div>', unsafe_allow_html=True)
    st.markdown("""
    <div style="text-align:center;margin:0.8rem 0;">
      <div style="font-family:'Playfair Display',serif;font-style:italic;color:#f7a8b8;font-size:0.95rem;line-height:1.9;">
        🎵 <em>"I found a love for me… I found a girl, beautiful and sweet.<br>
        Oh, I never knew you were the someone waiting for me."</em>
      </div>
      <a href="https://www.youtube.com/watch?v=2Vv-BfVoq4g" target="_blank"
         style="color:#f0c060;font-size:0.78rem;letter-spacing:0.08em;text-decoration:none;">
         ▶ Perfect — Ed Sheeran
      </a>
    </div>
    """, unsafe_allow_html=True)
    divider()
    user = st.text_input("✦ Username", placeholder="Who are you, my love?")
    pwd  = st.text_input("✦ Password", type="password", placeholder="Our little secret…")
    st.write("")
    if st.button("Enter Our World 💗"):
        if user == USERNAME and pwd == PASSWORD:
            st.session_state.slide = 2
            st.rerun()
        else:
            st.session_state.login_attempts += 1
            if st.session_state.login_attempts >= 3:
                st.error("😤 Ayush says: Only SraAyu is allowed here!")
            else:
                st.error("Wrong credentials, my love. Try again 💔")
    card_close()

# ================================
# SLIDE 2 — WELCOME
# ================================
elif st.session_state.slide == 2:
    progress_dots(2)
    card_open()
    st.markdown('<p class="page-title">Welcome to Wanaparthy Secrets</p>', unsafe_allow_html=True)
    st.markdown('<p class="page-subtitle">A space built just for you & me</p>', unsafe_allow_html=True)
    divider()
    st.markdown("""
    <p style="text-align:center;color:rgba(253,232,239,0.8);font-size:1rem;line-height:1.8;">
        This is your safe, secret space — where your feelings, thoughts,<br>
        and even your complaints about me are always welcome.<br><br>
        <span style="color:#f0c060;font-family:'Playfair Display',serif;font-size:1.1rem;font-style:italic;">
        "No matter what, I'm here. Always."
        </span><br><br>
        — Ayush 💌
    </p>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div style="text-align:center;margin:0.5rem 0 1rem;">
      <div style="font-family:'Playfair Display',serif;font-style:italic;color:#f7a8b8;font-size:0.92rem;line-height:1.9;">
        🎵 <em>"'Cause we were just kids when we fell in love,<br>
        not knowing what it was — I will not give you up this time."</em>
      </div>
      <a href="https://www.youtube.com/watch?v=2Vv-BfVoq4g" target="_blank"
         style="color:#f0c060;font-size:0.78rem;letter-spacing:0.08em;text-decoration:none;">
         ▶ Perfect — Ed Sheeran
      </a>
    </div>
    """, unsafe_allow_html=True)
    divider()
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Back"):
            st.session_state.slide = 1; st.rerun()
    with col2:
        if st.button("Let's Begin →"):
            st.session_state.slide = 3; st.rerun()
    card_close()

# ================================
# SLIDE 3 — MESSAGE FROM AYUSH
# ================================
elif st.session_state.slide == 3:
    progress_dots(3)
    card_open()
    st.markdown('<p class="page-title">💌 A Note from Ayush</p>', unsafe_allow_html=True)
    divider()
    st.markdown("""
    <div style="font-family:'Playfair Display',serif;font-size:1.05rem;color:rgba(253,232,239,0.9);line-height:2;text-align:center;">
        <p>My dearest SraAyu,</p>
        <p style="font-style:italic;color:#f7a8b8;">
            Every word you write here matters to me,<br>
            because <span style="color:#f0c060;">you</span> matter to me.
        </p>
        <p style="font-size:0.95rem;color:rgba(253,232,239,0.65);">
            This place was built so you never have to hold anything in.<br>
            Your joy, your anger, your silence — I want all of it.
        </p>
        <p style="color:#f0c060;font-size:1rem;">
            Be honest. Be you. I can handle it. 🌹
        </p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div style="text-align:center;margin:0.5rem 0 1rem;">
      <div style="font-family:'Playfair Display',serif;font-style:italic;color:#f7a8b8;font-size:0.92rem;line-height:1.9;">
        🎵 <em>"Oh, darling, just kiss me slow — your heart is all I own,<br>
        and in your eyes, you're holding mine."</em>
      </div>
      <a href="https://www.youtube.com/watch?v=2Vv-BfVoq4g" target="_blank"
         style="color:#f0c060;font-size:0.78rem;letter-spacing:0.08em;text-decoration:none;">
         ▶ Perfect — Ed Sheeran
      </a>
    </div>
    """, unsafe_allow_html=True)
    divider()
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Back"):
            st.session_state.slide = 2; st.rerun()
    with col2:
        if st.button("Continue →"):
            st.session_state.slide = 4; st.rerun()
    card_close()

# ================================
# SLIDE 4 — DAILY CHECK-IN
# ================================
elif st.session_state.slide == 4:
    progress_dots(4)
    card_open()
    st.markdown('<p class="page-title">Daily Check-In 🌸</p>', unsafe_allow_html=True)
    st.markdown('<p class="page-subtitle">Tell me everything about your day</p>', unsafe_allow_html=True)
    divider()
    q1 = st.text_area("🌙 How was your day, my love?", placeholder="Tell me everything — the good, the bad, the boring…", height=100)
    q2 = st.text_area("💭 Did you think of me today?", placeholder="Be honest… 😏", height=80)
    q3 = st.text_area("🌹 Is there anything you need from me?", placeholder="Anything at all — I'm here…", height=80)
    q4 = st.text_area("💌 Your message & question for Ayush today", placeholder="What's on your heart? Ask me anything…", height=100)
    q5 = st.text_area("🔤 Lambadi word of the day & its meaning", placeholder="Teach me something beautiful in your language 💗", height=80)
    st.markdown("""
    <div style="text-align:center;margin:1rem 0 0.5rem;">
      <div style="font-family:'Playfair Display',serif;font-style:italic;color:#f7a8b8;font-size:0.92rem;line-height:1.9;">
        🎵 <em>"Hold me close and hold me fast,<br>
        this magic spell you cast — this is la vie en rose."</em>
      </div>
      <a href="https://www.youtube.com/watch?v=9foKesji-Os" target="_blank"
         style="color:#f0c060;font-size:0.78rem;letter-spacing:0.08em;text-decoration:none;">
         ▶ La Vie en Rose — Emily Watts (Cover)
      </a>
      <div style="color:#f0c060;font-size:0.8rem;margin-top:0.3rem;font-family:'Playfair Display',serif;font-style:italic;">
        ⭐ This is Ayush's all-time favourite song 💛
      </div>
    </div>
    """, unsafe_allow_html=True)
    divider()
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Back"):
            st.session_state.slide = 3; st.rerun()
    with col2:
        if st.button("Next →"):
            st.session_state.form_data.update({
                "Day": q1, "Remembered": q2, "Need": q3,
                "MessageToAyush": q4, "LambadiWord": q5
            })
            st.session_state.slide = 5; st.rerun()
    card_close()

# ================================
# SLIDE 5 — GRIEVANCE FORM
# ================================
elif st.session_state.slide == 5:
    progress_dots(5)
    card_open()
    st.markdown('<p class="page-title">Your Grievance 🥀</p>', unsafe_allow_html=True)
    st.markdown('<p class="page-subtitle">Your complaints are safe here — I promise to listen</p>', unsafe_allow_html=True)
    divider()
    title     = st.text_input("📝 Give this a title", placeholder="e.g. 'He ignored my text again…'")
    grievance = st.text_area("💔 What is bothering you?", placeholder="Pour it all out. I'm reading every word…", height=130)

    mood = st.selectbox("🎭 Your current mood", [
        "😡 Angry", "😢 Sad", "😐 Neutral", "😊 Happy",
        "🥺 Hurt", "😤 Frustrated", "😌 At peace", "🤩 Excited"
    ])
    st.write("")
    severity = st.slider("🌡️ How severe is this feeling? (1 = mild, 10 = very intense)", 1, 10, 5)
    st.markdown(f"""
    <div style="text-align:center;font-size:0.85rem;color:rgba(253,232,239,0.5);margin-top:-0.5rem;">
        {'💗' * severity}{'🤍' * (10 - severity)}
    </div>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div style="text-align:center;margin:1rem 0 0.5rem;">
      <div style="font-family:'Playfair Display',serif;font-style:italic;color:#f7a8b8;font-size:0.92rem;line-height:1.9;">
        🎵 <em>"When you kiss me, heaven sighs,<br>
        and though I close my eyes — I see la vie en rose."</em>
      </div>
      <a href="https://www.youtube.com/watch?v=9foKesji-Os" target="_blank"
         style="color:#f0c060;font-size:0.78rem;letter-spacing:0.08em;text-decoration:none;">
         ▶ La Vie en Rose — Emily Watts (Cover)
      </a>
      <div style="color:#f0c060;font-size:0.8rem;margin-top:0.3rem;font-family:'Playfair Display',serif;font-style:italic;">
        ⭐ This is Ayush's all-time favourite song 💛
      </div>
    </div>
    """, unsafe_allow_html=True)
    divider()
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Back"):
            st.session_state.slide = 4; st.rerun()
    with col2:
        if st.button("Next →"):
            st.session_state.form_data.update({
                "Title": title, "Grievance": grievance,
                "Mood": mood, "Severity": severity
            })
            st.session_state.slide = 6; st.rerun()
    card_close()

# ================================
# SLIDE 6 — THE BLOCK QUESTION
# ================================
elif st.session_state.slide == 6:
    progress_dots(6)
    card_open()
    st.markdown('<p class="page-title">The Question 🚪</p>', unsafe_allow_html=True)
    st.markdown('<p class="page-subtitle">I have to ask…</p>', unsafe_allow_html=True)
    divider()
    st.markdown("""
    <div class="quote-box">
        Blocking me isn't just pressing a button —<br>
        it cuts off the only line between my heart and yours.
    </div>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div style="text-align:center;margin:0.5rem 0 1rem;">
      <div style="font-family:'Playfair Display',serif;font-style:italic;color:#f7a8b8;font-size:0.92rem;line-height:1.9;">
        🎵 <em>"When you press me to your heart, I'm in a world apart —<br>
        a world where roses bloom."</em>
      </div>
      <a href="https://www.youtube.com/watch?v=9foKesji-Os" target="_blank"
         style="color:#f0c060;font-size:0.78rem;letter-spacing:0.08em;text-decoration:none;">
         ▶ La Vie en Rose — Emily Watts (Cover)
      </a>
      <div style="color:#f0c060;font-size:0.8rem;margin-top:0.3rem;font-family:'Playfair Display',serif;font-style:italic;">
        ⭐ This is Ayush's all-time favourite song 💛
      </div>
    </div>
    """, unsafe_allow_html=True)
    reply = st.text_area(
        "😶 Why did you block me? (you don't have to answer, but I hope you do)",
        placeholder="I'm not angry. I just want to understand…", height=120
    )
    block_again = st.selectbox(
        "🔮 Do you have any future plans to block me again?",
        [
            "No, never again 💗",
            "Maybe, if you make me angry 😤",
            "I don't know yet… 🤷",
            "Only if you deserve it 😏",
            "Not if you behave 😌",
            "I promise I won't 🥺",
        ]
    )
    divider()
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Back"):
            st.session_state.slide = 5; st.rerun()
    with col2:
        if st.button("Submit 💌"):
            data = st.session_state.form_data
            new_row = pd.DataFrame([{
                "Timestamp":     datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
                "Title":         data.get("Title", ""),
                "Grievance":     data.get("Grievance", ""),
                "Mood":          data.get("Mood", ""),
                "Severity":      data.get("Severity", ""),
                "Her Reply":     reply,
                "BlockAgain":    block_again,
                "Day":           data.get("Day", ""),
                "Remembered":    data.get("Remembered", ""),
                "Need":          data.get("Need", ""),
                "MessageToAyush":data.get("MessageToAyush", ""),
                "LambadiWord":   data.get("LambadiWord", ""),
            }])
            old     = pd.read_csv(DATA_FILE)
            updated = pd.concat([old, new_row], ignore_index=True)
            updated.to_csv(DATA_FILE, index=False)
            st.session_state.slide = 7; st.rerun()
    card_close()

# ================================
# SLIDE 7 — CONFIRMATION
# ================================
elif st.session_state.slide == 7:
    progress_dots(7)
    card_open()
    st.markdown('<p class="page-title">Delivered 💌</p>', unsafe_allow_html=True)
    divider()
    st.markdown("""
    <div style="text-align:center;font-family:'Playfair Display',serif;color:rgba(253,232,239,0.85);font-size:1.05rem;line-height:2.2;">
        <p style="font-size:2.5rem;">💗</p>
        <p>Your intimate conversation has been safely<br>
        delivered to <span style="color:#f0c060;">Ayush</span>, my dear SraAyu.</p>
        <p style="font-style:italic;color:#f7a8b8;font-size:0.95rem;">
            He will read every single word. Promise.
        </p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div style="text-align:center;margin:0.5rem 0 1rem;">
      <div style="font-family:'Playfair Display',serif;font-style:italic;color:#f7a8b8;font-size:0.92rem;line-height:1.9;">
        🎵 <em>"Dil ke is ghar mein aake ek ladki,<br>
        chupke chupke thake ek ladki… Are are are o…"</em>
      </div>
      <a href="https://youtu.be/QIrsf8pLOZA?si=wZFeJuuBEccrOBeJ" target="_blank"
         style="color:#f0c060;font-size:0.78rem;letter-spacing:0.08em;text-decoration:none;">
         ▶ Aare Aare — KK, Makkhi (2012)
      </a>
    </div>
    """, unsafe_allow_html=True)
    divider()
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Back"):
            st.session_state.slide = 6; st.rerun()
    with col2:
        if st.button("Continue →"):
            st.session_state.slide = 8; st.rerun()
    card_close()

# ================================
# SLIDE 8 — ABOUT
# ================================
elif st.session_state.slide == 8:
    progress_dots(8)
    card_open()
    st.markdown('<p class="page-title">About This Portal 🌹</p>', unsafe_allow_html=True)
    divider()
    st.markdown("""
    <div style="text-align:center;color:rgba(253,232,239,0.8);font-family:'Lato',sans-serif;line-height:2;font-size:0.95rem;">
        <p>This portal was created by <span style="color:#f0c060;font-weight:700;">Ayush</span>,
        exclusively for his <span style="color:#f7a8b8;font-weight:700;">SraAyu</span> 💗</p>
        <p style="font-family:'Playfair Display',serif;font-style:italic;color:#f7a8b8;">
            "Built with love, protected by loyalty."
        </p>
        <p style="color:rgba(232,35,74,0.8);font-size:0.85rem;">
            ⚠️ Warning: If any other girl uses or sees this portal,
            SraAyu has full rights to scratch her face. 💅
        </p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("""
    <div style="text-align:center;margin:0.5rem 0 1rem;">
      <div style="font-family:'Playfair Display',serif;font-style:italic;color:#f7a8b8;font-size:0.92rem;line-height:1.9;">
        🎵 <em>"Jaan ke sab kuch ek ladki, bol na kyun kuch ek ladki —<br>
        phir bhi kabhi tu manegi… Are are are o…"</em>
      </div>
      <a href="https://youtu.be/QIrsf8pLOZA?si=wZFeJuuBEccrOBeJ" target="_blank"
         style="color:#f0c060;font-size:0.78rem;letter-spacing:0.08em;text-decoration:none;">
         ▶ Aare Aare — KK, Makkhi (2012)
      </a>
    </div>
    """, unsafe_allow_html=True)
    divider()
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Back"):
            st.session_state.slide = 7; st.rerun()
    with col2:
        if st.button("View History 📜"):
            st.session_state.slide = 9; st.rerun()
    card_close()

# ================================
# SLIDE 9 — HISTORY & ANALYTICS
# ================================
elif st.session_state.slide == 9:
    progress_dots(9)
    card_open()
    st.markdown('<p class="page-title">Our Story So Far 📜</p>', unsafe_allow_html=True)
    st.markdown('<p class="page-subtitle">Every conversation, saved with love</p>', unsafe_allow_html=True)
    st.markdown("""
    <div style="text-align:center;margin:0.3rem 0 0.8rem;">
      <div style="font-family:'Playfair Display',serif;font-style:italic;color:#f7a8b8;font-size:0.9rem;line-height:1.9;">
        🎵 <em>"Wo chup rehti hai, par hume khabre milti hai —<br>
        tab kya hota hai, jab ye nazrein milti hai… Are are are o…"</em>
      </div>
      <a href="https://youtu.be/QIrsf8pLOZA?si=wZFeJuuBEccrOBeJ" target="_blank"
         style="color:#f0c060;font-size:0.78rem;letter-spacing:0.08em;text-decoration:none;">
         ▶ Aare Aare — KK, Makkhi (2012)
      </a>
      &nbsp;&nbsp;|&nbsp;&nbsp;
      <div style="display:inline;font-family:'Playfair Display',serif;font-style:italic;color:#f7a8b8;font-size:0.9rem;">
        🎵 <em>"Baby, I'm dancing in the dark with you between my arms,<br>
        barefoot on the grass — darling, you look perfect tonight."</em>
      </div>
      <a href="https://www.youtube.com/watch?v=2Vv-BfVoq4g" target="_blank"
         style="color:#f0c060;font-size:0.78rem;letter-spacing:0.08em;text-decoration:none;">
         ▶ Perfect — Ed Sheeran
      </a>
      &nbsp;&nbsp;|&nbsp;&nbsp;
      <div style="display:inline;font-family:'Playfair Display',serif;font-style:italic;color:#f7a8b8;font-size:0.9rem;">
        🎵 <em>"Give your heart and soul to me —<br>
        and life will always be la vie en rose."</em>
      </div>
      <a href="https://www.youtube.com/watch?v=9foKesji-Os" target="_blank"
         style="color:#f0c060;font-size:0.78rem;letter-spacing:0.08em;text-decoration:none;">
         ▶ La Vie en Rose — Emily Watts (Cover)
      </a>
    </div>
    """, unsafe_allow_html=True)
    divider()

    if not st.session_state.history_unlock:
        st.markdown('<p style="text-align:center;color:rgba(253,232,239,0.6);">🔒 Enter password to unlock our memories</p>', unsafe_allow_html=True)
        pwd = st.text_input("Password", type="password", placeholder="Our little secret…")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("← Back"):
                st.session_state.slide = 8; st.rerun()
        with col2:
            if st.button("Unlock 🔓"):
                if pwd == PASSWORD:
                    st.session_state.history_unlock = True; st.rerun()
                else:
                    st.error("Wrong password 💔")
    else:
        if st.button("← Back"):
            st.session_state.slide = 8; st.rerun()

        df = pd.read_csv(DATA_FILE)

        if df.empty:
            st.markdown('<p style="text-align:center;color:rgba(253,232,239,0.5);">No entries yet, my love. Start writing 💗</p>', unsafe_allow_html=True)
        else:
            # ---- Metrics ----
            total     = len(df)
            avg_sev   = round(df["Severity"].astype(float).mean(), 1) if "Severity" in df.columns else "—"
            top_mood  = df["Mood"].mode()[0] if "Mood" in df.columns else "—"
            no_block  = df[df["BlockAgain"] == "No, never again 💗"].shape[0] if "BlockAgain" in df.columns else 0

            st.markdown(f"""
            <div class="metric-row">
              <div class="metric-card">
                <div class="metric-val">{total}</div>
                <div class="metric-lbl">Conversations</div>
              </div>
              <div class="metric-card">
                <div class="metric-val">{avg_sev}</div>
                <div class="metric-lbl">Avg Severity</div>
              </div>
              <div class="metric-card">
                <div class="metric-val">{no_block}</div>
                <div class="metric-lbl">Never Block Again</div>
              </div>
            </div>
            """, unsafe_allow_html=True)

            divider()

            # ---- Mood distribution ----
            if "Mood" in df.columns and not df["Mood"].dropna().empty:
                st.markdown("**🎭 Mood Distribution**")
                mood_counts = df["Mood"].value_counts().reset_index()
                mood_counts.columns = ["Mood", "Count"]
                st.bar_chart(mood_counts.set_index("Mood"))

            # ---- Severity over time ----
            if "Severity" in df.columns and "Timestamp" in df.columns:
                st.markdown("**🌡️ Severity Over Time**")
                sev_df = df[["Timestamp", "Severity"]].copy()
                sev_df["Severity"] = pd.to_numeric(sev_df["Severity"], errors="coerce")
                sev_df = sev_df.dropna()
                if not sev_df.empty:
                    st.line_chart(sev_df.set_index("Timestamp")["Severity"])

            # ---- Block Again answers ----
            if "BlockAgain" in df.columns and not df["BlockAgain"].dropna().empty:
                st.markdown("**🔮 Block Again Responses**")
                block_counts = df["BlockAgain"].value_counts().reset_index()
                block_counts.columns = ["Response", "Count"]
                st.bar_chart(block_counts.set_index("Response"))

            divider()

            # ---- Full history ----
            st.markdown("**📋 Full Conversation Log**")
            st.dataframe(df.iloc[::-1], use_container_width=True)

            # ---- Download ----
            csv_bytes = df.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="⬇️ Download Our Memories (.csv)",
                data=csv_bytes,
                file_name="wanaparthy_secrets.csv",
                mime="text/csv"
            )
    card_close()
