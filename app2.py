
import streamlit as st
import textwrap
from datetime import datetime

from hh import (
    get_best_answer,
    load_data,
    build_vocab,
    auto_correct
)

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="NEXUS | AI Learning Assistant",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# 2. SESSION STATE
# =====================================================

defaults = {
    "logged_in": False,
    "chat_history": [],
    "subject": "Science",
    "answer_type": "Detailed",
    "pending_question": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =====================================================
# 3. HTML RENDERING HELPER
# =====================================================

def render_html(content):
    st.html(textwrap.dedent(content).strip())


# =====================================================
# 4. CUSTOM CSS
# =====================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #090E1B;
    --sidebar: #10182A;
    --card: #151F33;
    --border: #293956;
    --purple: #A78BFA;
    --blue: #38BDF8;
    --muted: #94A3B8;
    --white: #F1F5F9;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: var(--bg);
    color: var(--white);
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    color: var(--white) !important;
    font-weight: 750 !important;
}

p {
    line-height: 1.7;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background: var(--sidebar);
    border-right: 1px solid var(--border);
}

section[data-testid="stSidebar"] .block-container {
    padding-top: 1.5rem;
}

/* Buttons */

.stButton > button {
    background: linear-gradient(120deg, #635BFF, #8B5CF6);
    color: white;
    border: 1px solid transparent;
    border-radius: 11px;
    font-weight: 600;
    min-height: 42px;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: linear-gradient(120deg, #5145E5, #7C3AED);
    color: white;
    border: 1px solid #A78BFA;
    transform: translateY(-1px);
}

/* Inputs */

.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    background: #151F33;
    color: white;
    border-radius: 10px;
}

/* Chat messages */

[data-testid="stChatMessage"] {
    background: #121C30;
    border: 1px solid #293956;
    border-radius: 15px;
    padding: 16px;
    margin-bottom: 15px;
}

/* Chat input */

[data-testid="stChatInput"] {
    border: 1px solid #394867;
    border-radius: 14px;
}

/* Metrics */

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

/* Dividers */

hr {
    border-color: #293956;
}

/* Custom styles */

.nexus-gradient {
    background: linear-gradient(90deg, #A78BFA, #38BDF8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 800;
}

.nexus-card {
    background: linear-gradient(135deg, #151F35, #1A2540);
    border: 1px solid #344466;
    border-radius: 18px;
    padding: 24px;
    margin-bottom: 15px;
}

.nexus-label {
    color: #A78BFA;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
}

.nexus-muted {
    color: #94A3B8;
    font-size: 14px;
}

.nexus-footer {
    text-align: center;
    color: #71819C;
    font-size: 12px;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 5. LOGIN SCREEN
# =====================================================

if not st.session_state.logged_in:

    st.markdown("<br><br>", unsafe_allow_html=True)

    left, center, right = st.columns([1, 2, 1])

    with center:

        render_html("""
        <div style="
            background:linear-gradient(135deg,#151F35,#1A2540);
            border:1px solid #344466;
            border-radius:24px;
            padding:50px 25px;
            text-align:center;
        ">

            <div style="font-size:65px;">🌌</div>

            <div class="nexus-label">
                NEXT GENERATION LEARNING
            </div>

            <h1 style="font-size:48px;margin:12px 0;">
                <span class="nexus-gradient">NEXUS</span>
            </h1>

            <p style="color:#A5B4CF;font-size:17px;">
                Your Intelligent Learning Companion
            </p>

            <p style="color:#8292AD;font-size:13px;">
                Learn smarter. Understand deeper. Achieve more.
            </p>

        </div>
        """)

        st.write("")

        if st.button(
            "🚀 Continue as Student",
            type="primary",
            use_container_width=True
        ):
            st.session_state.logged_in = True
            st.rerun()

        st.markdown(
            "<p style='text-align:center;color:#71819C;font-size:12px;'>"
            "NEXUS AI • Academic Learning Platform"
            "</p>",
            unsafe_allow_html=True
        )

    st.stop()


# =====================================================
# 6. LOAD AI ENGINE
# =====================================================

@st.cache_resource
def initialize_engine():

    dataset = load_data()
    vocabulary = build_vocab(dataset)

    return dataset, vocabulary


try:

    data, vocab = initialize_engine()

except Exception as e:

    st.error("Unable to load the NEXUS learning database.")
    st.exception(e)
    st.stop()


# =====================================================
# 7. SIDEBAR
# =====================================================

with st.sidebar:

    render_html("""
    <div style="padding:10px 0 15px 0;">

        <h1 style="
            font-size:32px;
            margin-bottom:0;
            color:#A78BFA !important;
        ">
            🌌 NEXUS
        </h1>

        <p style="
            color:#8FA1C0;
            font-size:11px;
            letter-spacing:2px;
        ">
            AI LEARNING PLATFORM
        </p>

    </div>
    """)

    st.divider()

    st.markdown("### Navigation")

    st.markdown("📚 **AI Learning Assistant**")

    st.divider()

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

    if st.button(
        "＋  Start New Chat",
        use_container_width=True
    ):

        st.session_state.chat_history = []
        st.rerun()

    if st.button(
        "🚪  Sign Out",
        use_container_width=True
    ):

        st.session_state.logged_in = False
        st.session_state.chat_history = []
        st.rerun()

    st.divider()

    render_html("""
    <div style="
        color:#8292AD;
        font-size:12px;
        line-height:1.8;
    ">
        <b style="color:#A78BFA;">NEXUS v4.0</b><br>
        Intelligent Academic Assistant<br>
        Empowering students through AI.
    </div>
    """)


# =====================================================
# 8. MAIN DASHBOARD HEADER
# =====================================================

render_html("""
<div style="margin-bottom:25px;">

    <div class="nexus-label">
        YOUR PERSONAL LEARNING SPACE
    </div>

    <h1 style="font-size:38px;margin:10px 0;">
        Welcome to <span class="nexus-gradient">NEXUS</span> 👋
    </h1>

    <p style="color:#94A3B8;font-size:15px;">
        Ask questions, explore concepts and improve
        your understanding with AI.
    </p>

</div>
""")


# =====================================================
# 9. DASHBOARD METRICS
# =====================================================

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


# =====================================================
# 10. LEARNING PREFERENCES
# =====================================================

st.markdown("### ⚙️ Learning Preferences")

col1, col2 = st.columns(2)

with col1:

    st.selectbox(
        "Select Subject",
        ["Science", "Commerce"],
        key="subject"
    )

with col2:

    st.selectbox(
        "Response Style",
        ["Short", "Detailed"],
        key="answer_type"
    )


selected_subject = (
    "science"
    if st.session_state.subject == "Science"
    else "commerce"
)

selected_type = (
    "short"
    if st.session_state.answer_type == "Short"
    else "long"
)

st.divider()


# =====================================================
# 11. WELCOME SCREEN AND SUGGESTIONS
# =====================================================

if not st.session_state.chat_history:

    render_html("""
    <div class="nexus-card" style="text-align:center;padding:35px 20px;">

        <div style="font-size:45px;">✨</div>

        <h2 style="margin:10px 0;">
            What would you like to learn today?
        </h2>

        <p style="color:#94A3B8;">
            Enter your academic question below.
            NEXUS is ready to help.
        </p>

    </div>
    """)

    st.markdown("### 💡 Suggested Questions")

    suggestions = [
        "Explain Newton's Laws of Motion",
        "What is Artificial Intelligence?",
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


# =====================================================
# 12. CHAT HISTORY
# =====================================================

else:

    st.markdown("### 💬 Your Conversation")

    for chat in st.session_state.chat_history:

        with st.chat_message(
            "user",
            avatar="👨‍🎓"
        ):

            st.markdown(chat["question"])

            st.caption(
                chat.get("timestamp", "")
            )

        with st.chat_message(
            "assistant",
            avatar="🌌"
        ):

            st.markdown(chat["answer"])

            if chat.get("matched") is not None:

                with st.expander("Answer matching details"):
                    st.write(chat["matched"])

            st.caption("NEXUS AI • Academic Assistant")


# =====================================================
# 13. QUESTION INPUT
# =====================================================

question = st.chat_input(
    "Ask NEXUS anything about your subject..."
)

pending = st.session_state.pop(
    "pending_question",
    None
)

if pending:
    question = pending


# =====================================================
# 14. AI ANSWER GENERATION
# =====================================================

if question:

    question = question.strip()

    if not question:

        st.warning("Please enter a question.")

    else:

        corrected = auto_correct(question, vocab)

        with st.spinner("🌌 NEXUS is analyzing your question..."):

            try:

                answer, matched = get_best_answer(
                    corrected,
                    data,
                    selected_type,
                    selected_subject
                )

                if answer is None or not str(answer).strip():

                    answer = (
                        "I couldn't find a suitable answer. "
                        "Please try asking your question differently."
                    )

                st.session_state.chat_history.append({

                    "question": question,

                    "answer": str(answer),

                    "matched": matched,

                    "type": selected_type,

                    "subject": selected_subject,

                    "timestamp": datetime.now().strftime(
                        "%d %b %Y • %I:%M %p"
                    )

                })

                st.rerun()

            except Exception as e:

                st.error("Something went wrong while generating your answer.")
                st.exception(e)


# =====================================================
# 15. FOOTER
# =====================================================

st.divider()

render_html("""
<div class="nexus-footer">

    <div style="
        color:#A78BFA;
        font-size:17px;
        font-weight:800;
        margin-bottom:5px;
    ">
        🌌 NEXUS v4.0
    </div>

    <p>
        Empowering Students Through Intelligent Learning
    </p>

    <p style="font-size:11px;color:#53647F;">
        AI Learning Assistant • Learn Smarter • Grow Faster
    </p>

</div>
""")
