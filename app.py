import streamlit as st
import random

st.set_page_config(page_title="Комплимент генератор", page_icon="💝", layout="centered")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Comfortaa:wght@400;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Comfortaa', cursive !important;
        background-color: #fff0f5 !important;
    }

    .main { background-color: #fff0f5; }

    .block-container {
        max-width: 480px;
        margin: auto;
        padding-top: 3rem;
    }

    h1 {
        text-align: center;
        color: #c23b71 !important;
        font-size: 26px !important;
    }

    .subtitle {
        text-align: center;
        color: #b07090;
        font-size: 14px;
        margin-bottom: 1.5rem;
    }

    .result-box {
        background: #fff;
        border: 1.5px solid #f4c0d1;
        border-radius: 16px;
        padding: 1.4rem 1.5rem;
        text-align: center;
        font-size: 18px;
        color: #333;
        margin-top: 1rem;
        box-shadow: 0 4px 16px rgba(212,83,126,0.10);
    }

    .stTextInput > div > div > input {
        border-radius: 50px !important;
        border: 1.5px solid #f4c0d1 !important;
        text-align: center !important;
        font-family: 'Comfortaa', cursive !important;
        font-size: 16px !important;
        background: #fff8fb !important;
    }

    .stButton > button {
        width: 100%;
        border-radius: 50px !important;
        background: linear-gradient(135deg, #ED93B1, #D4537E) !important;
        color: white !important;
        font-family: 'Comfortaa', cursive !important;
        font-size: 16px !important;
        font-weight: 700 !important;
        border: none !important;
        padding: 0.7rem 0 !important;
        box-shadow: 0 4px 16px rgba(212,83,126,0.28) !important;
    }

    .footer {
        text-align: center;
        color: #c9a0b0;
        font-size: 12px;
        margin-top: 2rem;
    }
</style>
""", unsafe_allow_html=True)

compliments = [
    "Сен өте керемет адамсың!",
    "Сенің күлкің бәрін қуантады!",
    "Сен өте ақылдысың!",
    "Сен бүгін өте жақсы көрінесің!",
    "Сен ең жақсы досқа лайықсың!",
    "Сенің жүрегің алтыннан!",
    "Сен не істесең де тамаша шығарасың!",
    "Сенімен бірге болу өте жақсы!",
    "Сен өзгелерге үлкен шабыт бересің!",
    "Сенің қайраттылығың таңғалдырады!",
    "Сен әрқашан жылуыңды бөлісесің!",
    "Сенің болашағың жарқын!",
]

st.markdown("# 💝 Комплимент генератор")
st.markdown('<p class="subtitle">Атыңды жазып, батырманы бас!</p>', unsafe_allow_html=True)

name = st.text_input("", placeholder="Атыңды жаз... (мысалы: Айгерім)")

if st.button("💖 Комплимент ал!"):
    compliment = random.choice(compliments)
    if name.strip():
        text = f"{name.strip()}, {compliment}"
    else:
        text = compliment
    st.markdown(f'<div class="result-box">❤️ {text} ❤️</div>', unsafe_allow_html=True)

st.markdown('<div class="footer">Мектеп жобасы • Комплимент генератор</div>', unsafe_allow_html=True)
