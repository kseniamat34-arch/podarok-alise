import streamlit as st
import random
import time
import base64

# Настройка страницы под мобильные телефоны
st.set_page_config(page_title="Для моей любимой лп 💖", page_icon="🌸", layout="centered")

# --- 1. СПИСОК КОМПЛИМЕНТОВ И КАРТИНОК ---
reasons = [
    ("Ты всегда умеешь поднять мне настроение, даже в самый грустный день ☀️", "pic1.jpg"),
    ("У тебя шутки лучше Ивана Золо 😂", "pic2.jpg"),
    ("Ты всегда искренне поддерживаешь меня во всех конченых идеях 🚀", "pic3.jpg"),
    ("С тобой можно и круто потусить, и уютно молчать часами ☕", "pic4.jpg"),
    ("Ты невероятно стильная обрыганка, у тебя идеальный вкус! ✨", "photo.jpg")
]

# --- 2. НАСТРОЙКА РОЗОВОГО ФОНА, СЕРДЕЧЕК И НАДПИСИ В УГЛУ (CSS) ---
st.markdown("""
    <style>
    .stApp { background-color: #FFF0F5 !important; overflow-x: hidden; }
    .main-title { font-size: 34px !important; font-weight: bold; color: #D87093; text-align: center; margin-bottom: 30px; position: relative; z-index: 2; }
    .compliment-box { background-color: #FFFFFF; border-radius: 20px; padding: 25px; border: 2px solid #FFB6C1; font-size: 20px; text-align: center; color: #4A4A4A; margin-top: 25px; margin-bottom: 25px; box-shadow: 0px 4px 15px rgba(216, 112, 147, 0.15); position: relative; z-index: 2; }
    div.stButton { text-align: center; position: relative; z-index: 2; }
    div.stButton > button { background-color: #FFB6C1 !important; color: white !important; border-radius: 25px !important; border: none !important; padding: 12px 35px !important; font-size: 18px !important; font-weight: bold !important; box-shadow: 0px 4px 10px rgba(0,0,0,0.1) !important; transition: all 0.3s ease !important; }
    div.stButton > button:hover { background-color: #FF69B4 !important; transform: scale(1.05); }
    
    /* Анимация летящих сердечек */
    .heart { position: fixed; top: -10%; font-size: 24px; color: #FF69B4; user-select: none; pointer-events: none; animation: fall linear infinite; z-index: 1; }
    @keyframes fall {
        0% { top: -10%; transform: translateX(0) rotate(0deg); opacity: 1; }
        100% { top: 110%; transform: translateX(100px) rotate(360deg); opacity: 0; }
    }
    
    /* НАДПИСЬ В ПРАВОМ НИЖНЕМ УГЛУ ЭКРАНА */
    .cringe-footer {
        position: fixed;
        bottom: 15px;
        right: 15px;
        font-size: 13px;
        color: #C71585;
        font-style: italic;
        opacity: 0.7;
        z-index: 10;
        font-family: 'Arial', sans-serif;
        background-color: rgba(255, 240, 245, 0.8);
        padding: 4px 8px;
        border-radius: 10px;
    }
    </style>
    
    <div class="heart" style="left: 10%; animation-duration: 6s; animation-delay: 0s;">❤️</div>
    <div class="heart" style="left: 25%; animation-duration: 8s; animation-delay: 2s;">💖</div>
    <div class="heart" style="left: 40%; animation-duration: 5s; animation-delay: 1s;">💕</div>
    <div class="heart" style="left: 55%; animation-duration: 7s; animation-delay: 3s;">❤️</div>
    <div class="heart" style="left: 70%; animation-duration: 6s; animation-delay: 1.5s;">💗</div>
    <div class="heart" style="left: 85%; animation-duration: 9s; animation-delay: 0.5s;">💖</div>
    
    <!-- Сама надпись на экране -->
    <div class="cringe-footer">(это мб кринж но я старалась)</div>
""", unsafe_allow_html=True)

# --- 3. СКРЫТЫЙ ПЛЕЕР ДЛЯ МУЗЫКИ ---
try:
    with open("music.mp3", "rb") as f:
        mp3_data = f.read()
    b64_audio = base64.b64encode(mp3_data).decode()
    st.markdown(f'<audio autoplay loop style="display:none;"><source src="data:audio/mp3;base64,{b64_audio}" type="audio/mp3"></audio>', unsafe_allow_html=True)
except FileNotFoundError:
    pass

st.markdown('<p class="main-title">🌸 Почему ты самая лучшая подруга? 🌸</p>', unsafe_allow_html=True)

# --- 4. ИНИЦИАЛИЗАЦИЯ ИГРЫ И СЧЕТЧИКА ---
if "viewed_indices" not in st.session_state:
    st.session_state.viewed_indices = []
    st.session_state.text = "Нажми на кнопку, чтобы узнать! 👇"
    st.session_state.img = None
    st.session_state.finished = False

if len(st.session_state.viewed_indices) >= len(reasons):
    st.session_state.finished = True

# --- 5. ЛОГИКА КНОПОК ---
col1, col2, col3 = st.columns()
with col2:
    if not st.session_state.finished:
        if st.button("🔮 Узнать причину", use_container_width=True):
            with st.spinner("Выбираю комплимент..."):
                time.sleep(0.4)
            
            available_indices = [i for i in range(len(reasons)) if i not in st.session_state.viewed_indices]
            chosen_index = random.choice(available_indices)
            
            st.session_state.viewed_indices.append(chosen_index)
            st.session_state.text, st.session_state.img = reasons[chosen_index]
            st.balloons()
            st.rerun()
    else:
        if st.button("🔄 Заново 💖", use_container_width=True):
            st.session_state.viewed_indices = []
            st.session_state.text = "Поехали по второму кругу! 👇"
            st.session_state.img = None
            st.session_state.finished = False
            st.rerun()

# --- 6. ВЫВОД ТЕКСТА ---
if st.session_state.finished:
    st.markdown('<div class="compliment-box">✨ На этом всё! На самом деле причин бесконечно много, но знай — ты самая лучшая! ✨</div>', unsafe_allow_html=True)
else:
    st.markdown(f'<div class="compliment-box">{st.session_state.text}</div>', unsafe_allow_html=True)

# --- 7. ВЫВОД КАРТИНКИ ИЛИ ФИНАЛЬНОЙ GIF ---
if st.session_state.finished:
    try:
        st.image("final.gif", use_container_width=True)
    except Exception:
        st.caption("🎉 (Здесь появится твоя гифка final.gif)")
else:
    if st.session_state.img:
        try:
            st.image(st.session_state.img, use_container_width=True)
        except Exception:
            st.caption("📸 (Здесь будет твое фото)")
