
"""
AI Text to Voice (Text-to-Speech) App

Converts text into natural speech using Google Text-to-Speech (gTTS).
Supports multiple languages including Indian languages.
Requires internet connection. No API key needed.
"""

from io import BytesIO

import streamlit as st
from gtts import gTTS


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="AI Text to Voice",
    page_icon="🔊",
    layout="wide"
)


# ==================================================
# 2. CUSTOM CSS - COLORFUL UI
# ==================================================

st.markdown("""
<style>

/* MAIN BACKGROUND */

.stApp {
    background: linear-gradient(
        135deg,
        #12002f 0%,
        #25105c 45%,
        #092b52 100%
    );
    color: #ffffff;
}

/* MAIN TITLE */

.main-title {
    font-size: 46px;
    font-weight: 900;
    text-align: center;
    background: linear-gradient(
        90deg,
        #ff66c4,
        #a78bfa,
        #38bdf8,
        #5eead4
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-top: 15px;
    margin-bottom: 10px;
}

/* SUBTITLE */

.subtitle {
    text-align: center;
    color: #d8caff;
    font-size: 17px;
    margin-bottom: 30px;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #190b3c,
        #241052,
        #102d55
    );
    border-right: 1px solid #7048c8;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #e9d5ff;
}

/* HEADINGS */

h1, h2, h3 {
    color: #e9d5ff;
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(
        90deg,
        #9333ea,
        #ec4899,
        #06b6d4
    );
    color: white;
    border: none;
    border-radius: 14px;
    height: 50px;
    font-size: 17px;
    font-weight: bold;
    width: 100%;
    transition: 0.3s ease;
}

.stButton > button:hover {
    background: linear-gradient(
        90deg,
        #ec4899,
        #8b5cf6
    );
    color: white;
    transform: translateY(-3px);
    box-shadow: 0 5px 20px #9333ea88;
}

/* METRIC CARDS */

div[data-testid="stMetric"] {
    background: linear-gradient(
        135deg,
        #32145f,
        #173e70
    );
    padding: 22px;
    border-radius: 18px;
    border: 1px solid #9b70ed;
    box-shadow: 0 5px 15px #00000033;
}

div[data-testid="stMetricValue"] {
    color: #67e8f9;
    font-weight: bold;
}

div[data-testid="stMetricLabel"] {
    color: #f0abfc;
}

/* TEXT AREA */

.stTextArea textarea {
    background-color: #201044;
    color: white;
    border: 1px solid #8b5cf6;
    border-radius: 12px;
}

/* FILE UPLOADER */

div[data-testid="stFileUploader"] {
    background: linear-gradient(
        135deg,
        #291452,
        #143d65
    );
    padding: 20px;
    border-radius: 18px;
    border: 1px dashed #c084fc;
}

/* SELECT BOX */

div[data-baseweb="select"] > div {
    background-color: #32145f;
    border-color: #8b5cf6;
    border-radius: 10px;
}

/* RADIO BUTTONS */

.stRadio label {
    color: #e9d5ff !important;
}

/* CHECKBOX */

.stCheckbox label {
    color: #e9d5ff !important;
}

/* AUDIO PLAYER */

audio {
    width: 100%;
    border-radius: 12px;
}

/* TABS */

.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
}

.stTabs [data-baseweb="tab"] {
    background: #32145f;
    color: #ffffff;
    border-radius: 10px;
    padding: 10px 20px;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(
        90deg,
        #9333ea,
        #ec4899
    );
    color: white;
}

/* DIVIDER */

hr {
    border-color: #7544b9;
}

/* ALERTS */

div[data-testid="stAlert"] {
    border-radius: 14px;
}

/* EXPANDER */

div[data-testid="stExpander"] {
    background: #26134c;
    border: 1px solid #8b5cf6;
    border-radius: 14px;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #c4b5fd;
    padding: 20px;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. LANGUAGE CONFIGURATION
# ==================================================

LANGUAGES = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Bengali": "bn",
    "Marathi": "mr",
    "Kannada": "kn",
    "Malayalam": "ml",
    "Gujarati": "gu",
    "Urdu": "ur",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Japanese": "ja",
}


# ==================================================
# 4. ACCENT CONFIGURATION
# ==================================================

ACCENTS = {
    "Indian": "co.in",
    "American": "com",
    "British": "co.uk",
    "Australian": "com.au",
}


# ==================================================
# 5. SAMPLE TEXT
# ==================================================

SAMPLES = {
    "English": "Hello! Welcome to my text to speech project. Have a great day.",
    "Hindi": "नमस्ते! मेरे टेक्स्ट टू स्पीच प्रोजेक्ट में आपका स्वागत है।",
    "Telugu": "నమస్కారం! నా టెక్స్ట్ టు స్పీచ్ ప్రాజెక్ట్‌కు స్వాగతం.",
}


# ==================================================
# 6. TEXT TO SPEECH FUNCTION
# ==================================================

def synthesize(
    text: str,
    lang: str,
    tld: str,
    slow: bool
) -> bytes:

    buf = BytesIO()

    gTTS(
        text=text,
        lang=lang,
        tld=tld,
        slow=slow
    ).write_to_fp(buf)

    return buf.getvalue()


# ==================================================
# 7. SIDEBAR SETTINGS
# ==================================================

st.sidebar.title("⚙️ Voice Settings")

st.sidebar.markdown("---")

st.sidebar.subheader("🌍 Select Language")

lang_name = st.sidebar.selectbox(
    "Choose Language",
    list(LANGUAGES.keys())
)

st.sidebar.markdown("---")

st.sidebar.subheader("🎙️ Voice Accent")

accent = "Indian"

if lang_name == "English":

    accent = st.sidebar.selectbox(
        "Choose Accent",
        list(ACCENTS.keys())
    )

else:

    st.sidebar.info(
        "Accent selection is available for English only."
    )

st.sidebar.markdown("---")

st.sidebar.subheader("🐢 Speech Speed")

slow = st.sidebar.checkbox(
    "Enable Slow Speech"
)

st.sidebar.markdown("---")

st.sidebar.info(
    "Tip: Enter text in the same language you select "
    "for better pronunciation."
)

st.sidebar.markdown("---")

st.sidebar.caption(
    "🔊 AI Text to Voice | Powered by gTTS"
)


# ==================================================
# 8. MAIN PAGE HEADER
# ==================================================

st.markdown(
    '<div class="main-title">🔊 AI Text to Voice</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="subtitle">
        Transform your written text into natural speech
        using Artificial Intelligence.
        <br>
        Supports multiple Indian and international languages.
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()


# ==================================================
# 9. INPUT SECTION
# ==================================================

st.subheader("✍️ Enter Your Text")

source = st.radio(
    "Choose Input Method",
    ["⌨️ Type Text", "📁 Upload TXT File"],
    horizontal=True
)

text = ""

if source == "⌨️ Type Text":

    text = st.text_area(
        "Your Text",
        value=SAMPLES.get(lang_name, ""),
        height=250,
        max_chars=5000,
        placeholder="Enter your text here..."
    )

else:

    file = st.file_uploader(
        "Upload a text file",
        type=["txt"]
    )

    if file:

        text = file.read().decode(
            "utf-8",
            errors="ignore"
        )

        st.text_area(
            "File Content",
            text,
            height=250,
            disabled=True
        )


# ==================================================
# 10. TEXT STATISTICS
# ==================================================

character_count = len(text)

word_count = len(text.split())

st.markdown("---")

st.subheader("📊 Text Statistics")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Characters",
        character_count
    )

with col2:

    st.metric(
        "Words",
        word_count
    )

with col3:

    st.metric(
        "Selected Language",
        lang_name
    )


# ==================================================
# 11. TEXT TO SPEECH CONVERSION
# ==================================================

st.markdown("---")

if st.button("🔊 Convert Text to Speech", type="primary"):

    if not text.strip():

        st.warning(
            "⚠️ Please enter some text before converting."
        )

    elif len(text) > 5000:

        st.warning(
            "Please limit your text to 5,000 characters."
        )

    else:

        with st.spinner(
            "🎵 Generating your audio... Please wait."
        ):

            try:

                audio = synthesize(
                    text,
                    LANGUAGES[lang_name],
                    ACCENTS[accent],
                    slow
                )

            except Exception as e:

                st.error(
                    f"Failed to generate audio: {e}. "
                    "Please check your internet connection."
                )

                st.stop()


        # ==================================================
        # 12. AUDIO OUTPUT
        # ==================================================

        st.success(
            "✅ Speech Generated Successfully!"
        )

        st.divider()

        st.subheader("🎧 Your Generated Voice")

        st.markdown(
            f"""
            <div style="
                background: linear-gradient(
                    135deg,
                    #7c3aed,
                    #db2777,
                    #0891b2
                );
                padding: 25px;
                border-radius: 20px;
                text-align: center;
                box-shadow: 0 8px 30px #9333ea66;
            ">

                <h2 style="color:white;">
                    🔊 Audio Ready!
                </h2>

                <p style="color:#fce7f3;">
                    Language: {lang_name}
                </p>

                <p style="color:#fce7f3;">
                    Words: {word_count}
                </p>

            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown("### 🎵 Listen to Your Audio")

        st.audio(
            audio,
            format="audio/mp3"
        )

        st.download_button(
            "⬇️ Download MP3",
            data=audio,
            file_name="speech.mp3",
            mime="audio/mpeg",
            use_container_width=True
        )


# ==================================================
# 13. INFORMATION SECTION
# ==================================================

st.markdown("---")

st.subheader("✨ Application Features")

col1, col2 = st.columns(2)

with col1:

    st.markdown(
        """
        <div style="
            background:linear-gradient(
                135deg,
                #32145f,
                #173e70
            );
            padding:20px;
            border-radius:16px;
            border-left:5px solid #ec4899;
        ">

            <h3 style="color:#f0abfc;">
                🌍 Multiple Languages
            </h3>

            <p style="color:#e9d5ff;">
                Convert text into speech in English,
                Hindi, Telugu, Tamil and many other languages.
            </p>

        </div>
        """,
        unsafe_allow_html=True
    )

with col2:

    st.markdown(
        """
        <div style="
            background:linear-gradient(
                135deg,
                #173e70,
                #174b50
            );
            padding:20px;
            border-radius:16px;
            border-left:5px solid #22d3ee;
        ">

            <h3 style="color:#67e8f9;">
                🎧 Audio Download
            </h3>

            <p style="color:#d1fae5;">
                Listen to your generated speech and
                download it as an MP3 audio file.
            </p>

        </div>
        """,
        unsafe_allow_html=True
    )


# ==================================================
# 14. FOOTER
# ==================================================

st.markdown("---")

st.markdown(
    """
    <div class="footer">

        🔊 <b>AI Text to Voice</b>

        <br><br>

        Built using Python, Streamlit and Google Text-to-Speech

        <br>

        Powered by gTTS

        <br><br>

        <small>
            Convert Text • Generate Voice • Download Audio
        </small>

    </div>
    """,
    unsafe_allow_html=True
)
