
import streamlit as st
from datetime import datetime

from hh import (
    get_best_answer,
    load_data,
    build_vocab,
    auto_correct
)

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="NEXUS | AI Learning Assistant",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# SESSION STATE
# ==========================================

defaults = {
    "logged_in": False,
    "chat_history": [],
    "subject": "Science",
    "answer_type": "Detailed"
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #090E1B;
    color: #E8EEFF;
}

/* Hide default header */
header[data-testid="stHeader"] {
    background: transparent;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1250px;
}

/* Headings */
h1, h2, h3 {
    color: #F1F5FF !important;
    font-weight: 800 !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #10182A;
    border-right: 1px solid #26334B;
}

section[data-testid="stSidebar"] h1 {
    color: #A78BFA !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(120deg, #635BFF, #8B5CF6);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.65rem 1rem;
    font-weight: 600;
    transition: 0.2s;
}

.stButton > button:hover {
    background: linear-gradient(120deg, #5145E5, #7C3AED);
    color: white;
    border: none;
    transform: translateY(-2px);
}

/* Inputs */
.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    background-color: #151F33;
    color: white;
    border-radius: 10px;
}

/* Chat input */
.stChatInput {
    border: 1px solid #394867;
    border-radius: 14px;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background: #121C30;
    border: 1px solid #263650;
    border-radius: 14px;
    padding: 15px;
    margin-bottom: 14px;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: #141F34;
    border: 1px solid #293956;
    padding: 18px;
    border-radius: 14px;
}

[data-testid="stMetricLabel"] {
    color: #A5B4CF;
}

[data-testid="stMetricValue"] {
    color: #A78BFA;
}

/* Divider */
hr {
    border-color: #263650;
}

/* Custom cards */
.nexus-card {
    background: linear-gradient(135deg, #151F35, #1A2540);
    border: 1px solid #344466;
    border-radius: 18px;
    padding: 25px;
    margin-bottom: 18px;
}

.nexus-gradient {
    background: linear-gradient(90deg, #A78BFA, #38BDF8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 800;
}

.nexus-muted {
    color: #9BAAC4;
    font-size: 14px;
}

.nexus-label {
    color: #A78BFA;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# LOGIN PAGE
# ==========================================

if not st.session_state.logged_in:

    st.markdown("<br><br>", unsafe_allow_html=True)

    left, center, right = st.columns([1, 2, 1])

    with center:

        st.markdown("""
        <div class="nexus-card" style="text-align:center; padding:55px 30px;">

            <div style="font-size:65px;">🌌</div>

            <div class="nexus-label">
                NEXT GENERATION LEARNING
            </div>

            <h1 style="font-size:48px;">
                <span class="nexus-gradient">NEXUS</span>
            </h1>

            <p style="color:#A5B4CF; font-size:17px;">
                Your Intelligent Learning Companion
            </p>

            <p style="color:#7F91B0; font-size:13px;">
                Learn smarter. Understand deeper.
                Achieve more.
            </p>

        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "🚀  Continue as Student",
            use_container_width=True,
            type="primary"
        ):
            st.session_state.logged_in = True
            st.rerun()

        st.caption("NEXUS AI • Academic Learning Platform")

    st.stop()


# ==========================================
# LOAD AI DATA
# ==========================================

@st.cache_resource
def initialize_engine():
    dataset = load_data()
    vocabulary = build_vocab(dataset)
    return dataset, vocabulary


try:
    data, vocab = initialize_engine()
except Exception as e:
    st.error(f"Unable to load the learning database: {e}")
    st.stop()


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("""
    <div style="padding:10px 0 20px 0;">

        <h1 style="font-size:30px; margin-bottom:0;">
            🌌 NEXUS
        </h1>

        <p style="color:#8FA1C0; font-size:12px;">
            AI LEARNING PLATFORM
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### Navigation")

    st.markdown("📚 **AI Learning Assistant**")

    st.markdown("### Your Activity")

    st.metric(
        "Total Questions",
        len(st.session_state.chat_history)
    )

    st.metric(
        "Current Subject",
        st.session_state.subject
    )

    st.divider()

    if st.button("＋  Start New Chat", use_container_width=True):
        st.session_state.chat_history = []
        st.rerun()

    if st.button("🚪  Sign Out", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.chat_history = []
        st.rerun()

    st.divider()

    st.markdown("""
    <div style="color:#8292AD; font-size:12px;">
        <b>NEXUS v4.0</b><br>
        Intelligent Academic Assistant<br><br>
        Designed for smarter learning.
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# MAIN DASHBOARD
# ==========================================

st.markdown("""
<div style="margin-bottom:25px;">

    <div class="nexus-label">
        YOUR PERSONAL LEARNING SPACE
    </div>

    <h1 style="font-size:38px;">
        Welcome to <span class="nexus-gradient">NEXUS</span>
    </h1>

    <p style="color:#94A3B8; font-size:15px;">
        Ask questions, explore concepts and
        improve your understanding with AI.
    </p>

</div>
""", unsafe_allow_html=True)


# ==========================================
# DASHBOARD METRICS
# ==========================================

total_questions = len(st.session_state.chat_history)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Questions Asked",
        total_questions
    )

with col2:
    st.metric(
        "Learning Subjects",
        "02"
    )

with col3:
    st.metric(
        "AI Engine",
        "Online"
    )


st.divider()


# ==========================================
# LEARNING CONTROLS
# ==========================================

st.markdown("### ⚙️ Learning Preferences")

col1, col2 = st.columns(2)

with col1:

    subject = st.selectbox(
        "Select Subject",
        ["Science", "Commerce"],
        key="subject"
    )

with col2:

    answer_type = st.selectbox(
        "Answer Format",
        ["Short", "Detailed"],
        key="answer_type"
    )


selected_subject = (
    "science" if subject == "Science"
    else "commerce"
)

selected_type = (
    "short" if answer_type == "Short"
    else "long"
)


st.divider()


# ==========================================
# WELCOME SCREEN
# ==========================================

if not st.session_state.chat_history:

    st.markdown("""
    <div class="nexus-card" style="text-align:center; padding:35px;">

        <div style="font-size:45px;">✨</div>

        <h2>What would you like to learn today?</h2>

        <p style="color:#94A3B8;">
            Enter your academic question below.
            NEXUS is ready to help you understand it.
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 💡 Try asking")

    suggestions = [
        "Explain Newton's Laws of Motion",
        "What is artificial intelligence?",
        "Explain the laws of thermodynamics",
        "What is demand and supply?"
    ]

    suggestion_cols = st.columns(2)

    for i, suggestion in enumerate(suggestions):

        with suggestion_cols[i % 2]:

            if st.button(
                suggestion,
                key=f"suggestion_{i}",
                use_container_width=True
            ):

                st.session_state.pending_question = suggestion
                st.rerun()


# ==========================================
# CHAT HISTORY
# ==========================================

else:

    st.markdown("### 💬 Your Conversation")

    for chat in st.session_state.chat_history:

        with st.chat_message("user", avatar="👨‍🎓"):

            st.markdown(chat["question"])

            st.caption(
                chat.get("timestamp", "")
            )

        with st.chat_message("assistant", avatar="🌌"):

            st.markdown(chat["answer"])

            if chat.get("matched") is not None:
                with st.expander("Answer matching details"):
                    st.write(chat["matched"])

            st.caption("NEXUS AI • Academic Assistant")


# ==========================================
# QUESTION PROCESSING
# ==========================================

question = st.chat_input(
    "Ask NEXUS anything about your subject..."
)

pending = st.session_state.pop(
    "pending_question",
    None
)

if pending:
    question = pending


if question:

    if not question.strip():
        st.warning("Please enter a question.")
        st.stop()

    corrected = auto_correct(question, vocab)

    with st.spinner("🌌 NEXUS is analyzing your question..."):

        try:

            answer, matched = get_best_answer(
                corrected,
                data,
                selected_type,
                selected_subject
            )

            if answer is None:
                answer = (
                    "I couldn't find a suitable answer. "
                    "Please try asking in a different way."
                )

            st.session_state.chat_history.append({

                "question": question,

                "answer": answer,

                "matched": matched,

                "type": selected_type,

                "subject": selected_subject,

                "timestamp": datetime.now().strftime(
                    "%d %b %Y • %I:%M %p"
                )

            })

            st.rerun()

        except Exception as e:

            st.error(
                f"Something went wrong while generating your answer: {e}"
            )

st.divider()

st.markdown("""
<div style="text-align:center; padding:15px;">

    <span style="color:#A78BFA; font-weight:800;">
        🌌 NEXUS v4.0
    </span>

    <p style="color:#71819C; font-size:12px;">
        Empowering Students Through Intelligent Learning
    </p>

</div>
""", unsafe_allow_html=True)
