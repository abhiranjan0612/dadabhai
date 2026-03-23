import streamlit as st
import time
import base64
from pathlib import Path

# Paths next to this script
APP_DIR = Path(__file__).resolve().parent
ASSETS_DIR = APP_DIR / "assets"

# Page config — wide layout lets the memory collage breathe
st.set_page_config(
    page_title="Happy Birthday Dadabhai 🎂",
    page_icon="🎂",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Initialize session state
if "gift_opened" not in st.session_state:
    st.session_state.gift_opened = False
if "candles_blown" not in st.session_state:
    st.session_state.candles_blown = False
if "cake_cut" not in st.session_state:
    st.session_state.cake_cut = False


def embed_audio(file_path: str):
    try:
        p = APP_DIR / file_path
        with open(p, "rb") as f:
            data = f.read()
            b64 = base64.b64encode(data).decode()
            audio_html = f"""
                <audio autoplay loop>
                    <source src="data:audio/mp3;base64,{b64}" type="audio/mp3">
                </audio>
            """
            st.markdown(audio_html, unsafe_allow_html=True)
    except Exception:
        pass


def render_step_indicator():
    """Shows where you are in the flow (gift → candles → cake → message)."""
    if not st.session_state.gift_opened:
        step = 1
    elif not st.session_state.candles_blown:
        step = 2
    elif not st.session_state.cake_cut:
        step = 3
    else:
        step = 4
    labels = ("Gift", "Candles", "Cut cake", "Message")
    dots = []
    for i in range(1, 5):
        if i < step:
            cls = "step-dot done"
        elif i == step:
            cls = "step-dot active"
        else:
            cls = "step-dot"
        dots.append(f'<span class="{cls}" aria-hidden="true"></span>')
    st.markdown(
        f"""
<div class="step-rail-wrap" role="navigation" aria-label="Birthday surprise steps">
    <div class="step-rail">{"".join(dots)}</div>
    <div class="step-rail-label">Step {step} of 4 · {labels[step - 1]}</div>
</div>
""",
        unsafe_allow_html=True,
    )


def _gallery_divider():
    st.markdown(
        '<div style="height:2px; margin: 28px 8px 24px 8px; background: linear-gradient(90deg, transparent 0%, rgba(251,191,36,0.45) 50%, transparent 100%); border-radius: 2px;"></div>',
        unsafe_allow_html=True,
    )


def _show_image_cell(fname: str, caption: str):
    path = ASSETS_DIR / fname
    if path.is_file():
        st.image(str(path), use_container_width=True)
        st.caption(caption)
    else:
        st.caption(f"(Photo not found: {fname})")


def show_photo_gallery_wow():
    """
    Story-driven collage: horizon (family) → empire + bridge moments → quiet love.
    Uses asymmetric columns for a stronger visual rhythm than a flat grid.
    """
    # Row 1 — full-bleed: the people everything is for
    st.markdown(
        '<div class="gallery-kicker">Where your heart always returns</div>',
        unsafe_allow_html=True,
    )
    _show_image_cell(
        "03_beach_family.png",
        "The togetherness you protect — even when days are long and calendars full.",
    )
    _gallery_divider()

    # Row 2 — split: built from scratch (work) | precious home + bridge moments
    st.markdown(
        '<div class="gallery-kicker">From empty hands to an empire — still making room for us</div>',
        unsafe_allow_html=True,
    )
    left, right = st.columns([1.55, 1], gap="large")
    with left:
        _show_image_cell(
            "05_office_celebration.png",
            "They cheer you where you built it all — step by step, from scratch.",
        )
    with right:
        _show_image_cell(
            "06_laptop_with_child.png",
            "Even in the busy hours, you show up — patient, present, ours.",
        )
        _show_image_cell(
            "01_family_birthday.png",
            "The small windows at home — cake, laughter, love — mean the world.",
        )
    _gallery_divider()

    # Row 3 — two-panel finale: tenderness (no photo repeated)
    st.markdown(
        '<div class="gallery-kicker">The softness behind the schedule</div>',
        unsafe_allow_html=True,
    )
    a, b = st.columns(2, gap="large")
    with a:
        _show_image_cell(
            "02_tender_moment.png",
            "Quiet minutes that say everything.",
        )
    with b:
        _show_image_cell(
            "04_with_baby.png",
            "Held close — always.",
        )


# ------------- CSS: warm gold & deep blue celebration -------------
st.markdown(
    """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,700;1,500&family=Outfit:wght@300;400;600;700&display=swap');

    html {
        -webkit-text-size-adjust: 100%;
    }

    .stApp {
        overflow-x: hidden;
        overflow-x: clip;
        background: radial-gradient(ellipse 120% 80% at 50% 0%, #1e293b 0%, #0f172a 45%, #020617 100%);
        padding-bottom: env(safe-area-inset-bottom, 0);
    }

    .main {
        background: radial-gradient(ellipse 120% 80% at 50% 0%, #1e293b 0%, #0f172a 45%, #020617 100%);
    }

    /* Readable padding on all viewports; respect notched phones */
    .main .block-container {
        padding-top: max(1.25rem, env(safe-area-inset-top)) !important;
        padding-left: max(0.75rem, env(safe-area-inset-left)) !important;
        padding-right: max(0.75rem, env(safe-area-inset-right)) !important;
        padding-bottom: 1rem !important;
        max-width: min(100vw, 1400px) !important;
        margin-left: auto !important;
        margin-right: auto !important;
        box-sizing: border-box !important;
    }

    @media (min-width: 640px) {
        .main .block-container {
            padding-left: max(1.5rem, env(safe-area-inset-left)) !important;
            padding-right: max(1.5rem, env(safe-area-inset-right)) !important;
        }
    }

    .main > div {
        padding-top: 0;
        padding-bottom: 1rem;
    }

    /* Stack Streamlit columns on small screens so layouts never squeeze sideways */
    @media (max-width: 768px) {
        div[data-testid="stHorizontalBlock"] {
            flex-direction: column !important;
            align-items: stretch !important;
            gap: 0.75rem !important;
        }
        div[data-testid="stHorizontalBlock"] > div[data-testid="column"] {
            width: 100% !important;
            min-width: 0 !important;
            flex: 1 1 auto !important;
        }
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    .title {
        font-family: 'Cormorant Garamond', serif;
        font-size: clamp(2.2rem, 6vw, 3.75rem);
        font-weight: 700;
        text-align: center;
        background: linear-gradient(135deg, #fde68a 0%, #fbbf24 35%, #f59e0b 55%, #e0f2fe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        filter: drop-shadow(0 4px 20px rgba(251, 191, 36, 0.35));
        margin: 0 0 12px 0;
        letter-spacing: 0.02em;
        line-height: 1.15;
    }

    .subtitle {
        font-family: 'Outfit', sans-serif;
        font-size: clamp(11px, 2.8vw, 13px);
        text-align: center;
        color: #cbd5e1;
        margin: 0 auto 20px auto;
        max-width: 22rem;
        font-weight: 400;
        letter-spacing: 0.35em;
        text-transform: uppercase;
        text-shadow: 0 2px 12px rgba(0,0,0,0.5);
        line-height: 1.5;
        padding: 0 4px;
    }

    @media (max-width: 480px) {
        .subtitle {
            letter-spacing: 0.14em;
            max-width: 100%;
        }
    }

    .step-rail-wrap {
        display: flex;
        flex-direction: column;
        align-items: center;
        gap: 10px;
        margin: 0 auto 28px auto;
        max-width: 100%;
        padding: 0 4px;
    }

    .step-rail {
        display: flex;
        flex-wrap: wrap;
        justify-content: center;
        align-items: center;
        gap: 10px;
    }

    .step-dot {
        width: 10px;
        height: 10px;
        border-radius: 50%;
        background: rgba(148, 163, 184, 0.45);
        box-shadow: 0 0 0 2px rgba(15, 23, 42, 0.6);
        flex-shrink: 0;
    }

    .step-dot.active {
        width: 14px;
        height: 14px;
        background: linear-gradient(135deg, #fbbf24, #f59e0b);
        box-shadow: 0 0 0 2px rgba(251, 191, 36, 0.5), 0 0 18px rgba(251, 191, 36, 0.45);
    }

    .step-dot.done {
        background: rgba(52, 211, 153, 0.75);
        box-shadow: 0 0 0 2px rgba(16, 185, 129, 0.35);
    }

    .step-rail-label {
        font-family: 'Outfit', sans-serif;
        font-size: clamp(11px, 3vw, 13px);
        color: #94a3b8;
        letter-spacing: 0.06em;
        text-align: center;
    }

    .big-icon {
        font-size: clamp(4.5rem, 38vw, 12.5rem);
        text-align: center;
        animation: floatIcon 3s ease-in-out infinite;
        filter: drop-shadow(0 10px 28px rgba(0,0,0,0.55));
        margin: 24px 0 16px 0;
        user-select: none;
    }

    @keyframes floatIcon {
        0%, 100% { transform: translateY(0px); }
        50%      { transform: translateY(-16px); }
    }

    .cake-container {
        text-align: center;
        padding: clamp(12px, 4vw, 28px) 0;
        margin: clamp(8px, 2vw, 24px) 0 clamp(8px, 2vw, 16px) 0;
        min-height: min(52vh, 320px);
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
    }

    @media (max-width: 480px) {
        .cake-container {
            min-height: auto;
        }
    }

    .cake-emoji {
        font-size: clamp(4.5rem, 38vw, 12.5rem);
        filter: drop-shadow(0 10px 25px rgba(0,0,0,0.55));
        animation: float 4s ease-in-out infinite;
    }

    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50%      { transform: translateY(-16px); }
    }

    .candles-wrapper {
        font-size: clamp(2rem, 12vw, 3.6rem);
        margin-bottom: clamp(-28px, -6vw, -36px);
        transition: all 0.5s ease;
        animation: flicker 2s infinite;
        text-align: center;
    }

    @keyframes flicker {
        0%,100% { opacity: 1;   filter: drop-shadow(0 0 10px rgba(255,230,150,1)); }
        50%     { opacity: 0.88; filter: drop-shadow(0 0 18px rgba(255,240,200,1)); }
    }

    .candles-blown {
        animation: blowOut 0.8s forwards;
    }

    @keyframes blowOut {
        0%   { opacity: 1; transform: scale(1); }
        100% { opacity: 0; transform: scale(0.5) translateY(-40px); }
    }

    .knife-icon {
        font-size: clamp(3.5rem, 28vw, 9.5rem);
        text-align: center;
        animation: floatKnife 3.5s ease-in-out infinite;
        margin: 24px 0 16px 0;
        filter: drop-shadow(0 10px 20px rgba(0,0,0,0.55));
    }

    @keyframes floatKnife {
        0%,100% { transform: translateY(0px) rotate(0deg); }
        50%     { transform: translateY(-12px) rotate(-5deg); }
    }

    .knife-cutting {
        animation: cutCake 0.8s forwards;
    }

    @keyframes cutCake {
        0%   { transform: translateY(0) rotate(0deg); }
        50%  { transform: translateY(-36px) rotate(-40deg); }
        100% { transform: translateY(50px) rotate(-85deg); opacity: 0; }
    }

    .instruction {
        font-family: 'Outfit', sans-serif;
        font-size: clamp(15px, 3.8vw, 17px);
        text-align: center;
        color: #f1f5f9;
        margin: 18px 8px;
        font-weight: 400;
        letter-spacing: 0.02em;
        text-shadow: 0 2px 10px rgba(0,0,0,0.6);
        line-height: 1.55;
        max-width: 26rem;
        margin-left: auto;
        margin-right: auto;
    }

    .message-box {
        background: linear-gradient(145deg, rgba(15,23,42,0.97) 0%, rgba(30,27,75,0.35) 100%);
        border-radius: clamp(18px, 4vw, 28px);
        padding: clamp(22px, 5vw, 36px) clamp(16px, 4vw, 32px);
        margin: 28px auto 20px auto;
        max-width: 42rem;
        width: 100%;
        box-sizing: border-box;
        box-shadow: 0 24px 80px rgba(0,0,0,0.55), 0 0 0 1px rgba(251, 191, 36, 0.2);
        backdrop-filter: blur(16px);
    }

    .message-title {
        font-family: 'Cormorant Garamond', serif;
        font-size: clamp(1.75rem, 4vw, 2.5rem);
        background: linear-gradient(135deg, #fde68a 0%, #fcd34d 40%, #93c5fd 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 22px;
        font-weight: 700;
    }

    .message-text {
        font-family: 'Outfit', sans-serif;
        font-size: clamp(15px, 3.6vw, 17px);
        line-height: 1.85;
        color: #e2e8f0;
        text-align: center;
        font-weight: 300;
        word-wrap: break-word;
        overflow-wrap: break-word;
    }

    .wish-item {
        margin: 10px 0;
        font-size: clamp(15px, 3.5vw, 16px);
        color: #f8fafc;
    }

    .final-wish {
        font-size: clamp(18px, 4.5vw, 2rem);
        background: linear-gradient(135deg, #fde68a 0%, #67e8f9 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 600;
        margin-top: 20px;
        line-height: 1.4;
    }

    .gallery-intro {
        font-family: 'Cormorant Garamond', serif;
        font-size: clamp(1.1rem, 4vw, 1.35rem);
        text-align: center;
        color: #fde68a;
        margin: 8px 8px 20px 8px;
        letter-spacing: 0.06em;
        line-height: 1.35;
    }

    .gallery-kicker {
        font-family: 'Outfit', sans-serif;
        font-size: clamp(0.62rem, 2.2vw, 0.7rem);
        letter-spacing: 0.12em;
        text-transform: uppercase;
        color: rgba(253, 230, 138, 0.88);
        text-align: center;
        margin: 8px 10px 16px 10px;
        line-height: 1.45;
    }

    @media (min-width: 640px) {
        .gallery-kicker {
            letter-spacing: 0.22em;
        }
    }

    div[data-testid="stImage"] img {
        border-radius: clamp(12px, 3vw, 18px);
        box-shadow: 0 20px 50px rgba(0, 0, 0, 0.5), 0 0 0 1px rgba(251, 191, 36, 0.12);
        max-width: 100%;
        height: auto;
    }

    .celebration {
        font-size: clamp(28px, 9vw, 46px);
        text-align: center;
        margin: 22px 0;
    }

    .stButton > button {
        background: linear-gradient(135deg, #b45309 0%, #f59e0b 50%, #0ea5e9 100%) !important;
        color: #fffbeb !important;
        font-family: 'Outfit', sans-serif !important;
        font-size: clamp(14px, 3.8vw, 16px) !important;
        font-weight: 600 !important;
        letter-spacing: 0.06em !important;
        padding: 16px 44px !important;
        min-height: 48px !important;
        border-radius: 999px !important;
        border: 1px solid rgba(253, 230, 138, 0.45) !important;
        box-shadow: 0 14px 36px rgba(15, 23, 42, 0.75) !important;
        transition: all 0.25s ease !important;
        text-transform: uppercase !important;
        width: 100%;
        box-sizing: border-box;
    }

    @media (hover: hover) and (pointer: fine) {
        .stButton > button:hover {
            transform: translateY(-2px) scale(1.02) !important;
            box-shadow: 0 20px 44px rgba(245, 158, 11, 0.35) !important;
        }
    }

    div[data-testid="stCaption"] {
        text-align: center !important;
        color: #94a3b8 !important;
        font-family: 'Outfit', sans-serif !important;
        font-size: clamp(0.72rem, 2.8vw, 0.8rem) !important;
        line-height: 1.45 !important;
        padding: 0 4px !important;
    }
</style>
""",
    unsafe_allow_html=True,
)


def show_fireworks():
    fireworks_html = """
    <style>
        .pyro {
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            z-index: 9999;
        }

        .pyro > .before, .pyro > .after {
            position: absolute;
            width: 5px;
            height: 5px;
            border-radius: 50%;
            box-shadow: 0 0 #fff, 0 0 #fff, 0 0 #fff, 0 0 #fff, 0 0 #fff, 0 0 #fff,
                        0 0 #fff, 0 0 #fff, 0 0 #fff, 0 0 #fff, 0 0 #fff, 0 0 #fff,
                        0 0 #fff, 0 0 #fff, 0 0 #fff, 0 0 #fff, 0 0 #fff, 0 0 #fff,
                        0 0 #fff, 0 0 #fff;
            animation: 1s bang ease-out infinite backwards,
                       1s gravity ease-in infinite backwards,
                       5s position linear infinite backwards;
        }

        .pyro > .after {
            animation-delay: 1.25s, 1.25s, 1.25s;
            animation-duration: 1.25s, 1.25s, 6.25s;
        }

        @keyframes bang {
            to {
                box-shadow: -120px -30px #ff006e, 80px -180px #00ff00, 30px -80px #00ffff,
                            -50px -120px #ffff00, -90px -80px #ff00ff, 60px -100px #ff9900,
                            -110px -110px #ff0066, 20px -160px #00ff99, 100px -70px #ffff99,
                            -80px -30px #ff00cc;
            }
        }

        @keyframes gravity {
            to {
                transform: translateY(150px);
                opacity: 0;
            }
        }

        @keyframes position {
            0%, 19.9% { margin-top: 10%; margin-left: 40%; }
            20%, 39.9% { margin-top: 40%; margin-left: 30%; }
            40%, 59.9% { margin-top: 20%; margin-left: 70%; }
            60%, 79.9% { margin-top: 30%; margin-left: 20%; }
            80%, 99.9% { margin-top: 30%; margin-left: 80%; }
        }
    </style>
    <div class="pyro">
        <div class="before"></div>
        <div class="after"></div>
    </div>
    <script>
        setTimeout(function() {
            const p = document.querySelector('.pyro');
            if (p) p.remove();
        }, 4000);
    </script>
    """
    st.components.v1.html(fireworks_html, height=400, scrolling=False)


# ---------------- Title ----------------
st.markdown(
    '<div class="title">Happy Birthday, Dadabhai</div>', unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">Built from scratch · Often on the clock · Always in our hearts</div>',
    unsafe_allow_html=True,
)

render_step_indicator()

if st.session_state.gift_opened:
    embed_audio("birthday.mp3")


# ---------------- Step 1: Gift Box ----------------
if not st.session_state.gift_opened:
    st.markdown('<div class="big-icon">🎁</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="instruction">Tap the button — your birthday surprise opens next.</div>',
        unsafe_allow_html=True,
    )

    if st.button("Open the gift", key="open_gift", use_container_width=True):
        st.session_state.gift_opened = True
        st.balloons()
        time.sleep(0.5)
        st.rerun()

# ---------------- Step 2: Cake with Candles ----------------
elif not st.session_state.candles_blown:
    candle_class = "candles-blown" if st.session_state.get("blowing", False) else ""

    st.markdown(
        f"""
    <div class="cake-container">
        <div class="candles-wrapper {candle_class}">
            🕯️ 🕯️ 🕯️
        </div>
        <div class="cake-emoji">🎂</div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="instruction">Make a wish — then tap &ldquo;Blow the candles.&rdquo;</div>',
        unsafe_allow_html=True,
    )

    if st.button("Blow the candles", key="blow_candles", use_container_width=True):
        st.session_state.blowing = True
        time.sleep(0.8)
        st.session_state.candles_blown = True
        st.balloons()
        time.sleep(0.5)
        st.rerun()

# ---------------- Step 3: Cut Cake ----------------
elif not st.session_state.cake_cut:
    knife_class = "knife-cutting" if st.session_state.get("cutting", False) else ""

    st.markdown(
        """
    <div class="cake-container">
        <div class="cake-emoji">🎂</div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    st.markdown(f'<div class="knife-icon {knife_class}">🔪</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="instruction">Time to cut the cake — then your message and photos appear.</div>',
        unsafe_allow_html=True,
    )

    if st.button("Cut the cake", key="cut_cake", use_container_width=True):
        st.session_state.cutting = True
        time.sleep(0.8)
        st.session_state.cake_cut = True
        st.balloons()
        time.sleep(0.5)
        st.rerun()

# ---------------- Step 4: Message + photos ----------------
else:
    st.markdown(
        """
    <div class="cake-container">
        <div class="cake-emoji">🍰</div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="celebration">✨ 🎊 🎉 💝 🎁 🎈 ✨</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        """
    <div class="message-box">
        <div class="message-title">For You, With Love</div>
        <div class="message-text">
            Dear Dadabhai,<br><br>
            We see how hard you work — how the phone rings, how meetings run long, how “home time”
            shrinks when duty calls. We don’t mistake your busyness for distance. We know what you’ve done:
            you built your place in the world <strong>from scratch</strong>, with discipline and courage few people truly understand.<br><br>
            And still — <strong>you love us so deeply.</strong> It shows in the small pauses you guard for us,
            in the way you soften when you’re with family, in the pride you carry for everyone under this roof.
            That love doesn’t need a perfect calendar to be real.<br><br>
            <strong>On your birthday, we wish you:</strong><br><br>
            <div class="wish-item">🏆 Pride in every brick of the empire you raised with your own hands</div>
            <div class="wish-item">🕯️ Breathing room — real rest — without guilt, when you can take it</div>
            <div class="wish-item">🏠 More unhurried evenings at home, and memories that don’t rush past</div>
            <div class="wish-item">💼 Sharp instincts in business, and peace when you finally switch off</div>
            <div class="wish-item">❤️ The certainty that we love you — not only for what you provide, but for who you are</div>
            <br>
            Thank you for carrying so much on your shoulders and still making room in your heart for us.
            May this year reward your hustle <em>and</em> give you moments that feel as full as your success.<br><br>
            <div class="final-wish">Many happy returns of the day, Dadabhai — our respect for you only grows. 🎂</div>
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="gallery-intro" style="margin: 36px 0 6px 0;">Your story — in a few frames</div>',
        unsafe_allow_html=True,
    )
    show_photo_gallery_wow()

    if st.button("Celebrate again", use_container_width=True, type="primary"):
        show_fireworks()
        st.balloons()
        time.sleep(0.6)
        st.balloons()
        time.sleep(0.6)
        st.balloons()
        st.success("Here’s to you, Dadabhai!")

st.markdown(
    """
<div style="text-align: center; color: #94a3b8; font-family: 'Outfit', sans-serif;
            font-size: 12px; letter-spacing: 0.25em; padding: 24px 16px;
            margin-top: 24px; font-weight: 400;">
    WITH LOVE · HAPPY BIRTHDAY
</div>
""",
    unsafe_allow_html=True,
)
