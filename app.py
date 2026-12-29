import html
import json
import os
from urllib.parse import parse_qs, urlparse

import requests
import streamlit as st

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass


# ---------------------------------------------------------------------------
# Page Setup (with custom centered graduation cap favicon)
# ---------------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FAVICON_PATH = os.path.join(BASE_DIR, "favicon.png")

st.set_page_config(
    page_title="StudyKit AI — YouTube-to-Study-Kit",
    page_icon=FAVICON_PATH if os.path.exists(FAVICON_PATH) else "📚",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------------------------------------------------------------------------
# Midnight Library Theme (Deep Indigo, Soft Violet & Warm Amber Highlighter)
# ---------------------------------------------------------------------------
st.markdown(
    """
<style>
    /* Deep Academic Midnight Background */
    .stApp {
        background:
            radial-gradient(circle at 12% 10%, rgba(124, 92, 252, 0.22) 0%, transparent 42%),
            radial-gradient(circle at 88% 8%, rgba(245, 158, 11, 0.10) 0%, transparent 34%),
            linear-gradient(180deg, #090D1F 0%, #0C1229 55%, #070B1A 100%);
        color: #F8FAFC;
    }
    [data-testid="stHeader"] {
        background: transparent !important;
    }
    .block-container {
        padding-top: 1.4rem !important;
        padding-bottom: 2.8rem !important;
        max-width: 1320px !important;
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #070B1A 0%, #0E1430 100%);
        border-right: 1px solid rgba(167, 139, 250, 0.22);
    }
    [data-testid="stSidebar"] * {
        color: #CBD5E1;
    }
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] h4 {
        color: #FFFFFF !important;
        font-weight: 700;
    }
    [data-testid="stSidebar"] input {
        background-color: #131A38 !important;
        color: #F8FAFC !important;
        border: 1px solid rgba(167, 139, 250, 0.35) !important;
        border-radius: 10px !important;
    }
    [data-testid="stSidebar"] hr {
        border-color: rgba(167, 139, 250, 0.18) !important;
    }

    /* Sidebar Brand Card */
    .sb-brand {
        background: linear-gradient(145deg, rgba(30, 27, 75, 0.95), rgba(15, 23, 52, 0.95));
        border: 1.5px solid #7C5CFC;
        box-shadow: 0 0 22px rgba(124, 92, 252, 0.26), inset 0 1px 0 rgba(221, 214, 254, 0.22);
        border-radius: 16px;
        padding: 1rem 1.05rem;
        margin-bottom: 1rem;
    }
    .sb-brand-row {
        display: flex;
        align-items: center;
        gap: 11px;
    }
    .sb-logo-dot {
        width: 38px;
        height: 38px;
        border-radius: 11px;
        background: linear-gradient(135deg, #5B21B6 0%, #7C5CFC 100%);
        border: 1px solid rgba(251, 191, 36, 0.55);
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
        box-shadow: 0 4px 12px rgba(124, 92, 252, 0.4);
    }
    .sb-brand-name {
        font-size: 1.08rem;
        font-weight: 800;
        color: #FFFFFF !important;
        line-height: 1.15;
    }
    .sb-brand-sub {
        font-size: 0.74rem;
        color: #C4B5FD !important;
        font-weight: 600;
        margin-top: 2px;
    }

    /* Sidebar Connection Status Pill */
    .sb-status {
        border-radius: 11px;
        padding: 0.55rem 0.85rem;
        font-size: 0.80rem;
        font-weight: 600;
        margin-top: 0.55rem;
        line-height: 1.35;
    }
    .sb-status-on {
        background: rgba(16, 185, 129, 0.14);
        border: 1px solid rgba(16, 185, 129, 0.55);
        color: #6EE7B7 !important;
    }
    .sb-status-idle {
        background: rgba(245, 158, 11, 0.11);
        border: 1px solid rgba(245, 158, 11, 0.42);
        color: #FCD34D !important;
    }
    .sb-status-err {
        background: rgba(244, 63, 94, 0.14);
        border: 1px solid rgba(244, 63, 94, 0.52);
        color: #FDA4AF !important;
    }
    .sb-section-label {
        font-size: 0.72rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: #A78BFA !important;
        font-weight: 700;
        margin: 0.75rem 0 0.35rem 0;
    }

    /* Hero Header Row */
    .hero-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 14px;
        padding: 1.25rem 1.45rem;
        border-radius: 20px;
        background: linear-gradient(135deg, rgba(23, 28, 61, 0.92) 0%, rgba(16, 20, 46, 0.92) 100%);
        border: 1px solid rgba(167, 139, 250, 0.28);
        box-shadow: 0 14px 36px rgba(0, 0, 0, 0.42);
        margin-bottom: 1.2rem;
    }
    .hero-title {
        font-size: 1.95rem;
        font-weight: 800;
        color: #FFFFFF;
        letter-spacing: -0.02em;
        line-height: 1.2;
    }
    .hero-title span {
        background: linear-gradient(90deg, #C4B5FD 0%, #FBBF24 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .hero-sub {
        font-size: 0.92rem;
        color: #94A3B8;
        margin-top: 0.3rem;
    }
    .hero-badge {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 0.48rem 1.05rem;
        border-radius: 9999px;
        background: rgba(124, 92, 252, 0.14);
        border: 1.5px solid #8B5CF6;
        color: #EDE9FE;
        font-size: 0.81rem;
        font-weight: 700;
        box-shadow: 0 0 18px rgba(124, 92, 252, 0.32);
    }
    .hero-badge-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #FBBF24;
        box-shadow: 0 0 10px #FBBF24;
    }

    /* Minimal Underlined Tabs */
    .stTabs [data-baseweb="tab-list"] {
        background: transparent !important;
        border-bottom: 1px solid rgba(148, 163, 184, 0.22) !important;
        padding: 0 0 2px 0 !important;
        gap: 1.6rem !important;
        margin-bottom: 1rem !important;
    }
    .stTabs [data-baseweb="tab"] {
        background: transparent !important;
        border: none !important;
        border-bottom: 2.5px solid transparent !important;
        padding: 0.55rem 0.2rem !important;
        color: #94A3B8 !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
    }
    .stTabs [aria-selected="true"] {
        color: #C4B5FD !important;
        border-bottom: 2.5px solid #7C5CFC !important;
        text-shadow: 0 0 14px rgba(124, 92, 252, 0.5);
    }
    .stTabs [data-baseweb="tab-highlight"] {
        background-color: #7C5CFC !important;
    }

    /* Inputs & Uploader */
    .stTextInput input,
    .stTextArea textarea,
    [data-baseweb="select"] > div {
        background-color: #101633 !important;
        color: #F8FAFC !important;
        border: 1px solid rgba(167, 139, 250, 0.32) !important;
        border-radius: 12px !important;
    }
    .stTextInput input:focus,
    .stTextArea textarea:focus {
        border-color: #8B5CF6 !important;
        box-shadow: 0 0 0 2px rgba(124, 92, 252, 0.25) !important;
    }
    [data-testid="stFileUploaderDropzone"] {
        background: rgba(16, 22, 51, 0.78) !important;
        border: 1.5px dashed rgba(167, 139, 250, 0.45) !important;
        border-radius: 16px !important;
    }

    /* Buttons */
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #6D28D9 0%, #7C5CFC 55%, #8B5CF6 100%) !important;
        border: 1px solid rgba(221, 214, 254, 0.4) !important;
        border-radius: 12px !important;
        color: #FFFFFF !important;
        font-weight: 700 !important;
        padding: 0.58rem 1rem !important;
        box-shadow: 0 6px 20px rgba(124, 92, 252, 0.38) !important;
        transition: all 0.2s ease;
    }
    .stButton > button[kind="primary"]:hover {
        box-shadow: 0 8px 26px rgba(124, 92, 252, 0.6) !important;
        transform: translateY(-1px);
    }
    .stButton > button[kind="secondary"],
    .stDownloadButton > button {
        background: #121836 !important;
        border: 1.2px solid rgba(167, 139, 250, 0.5) !important;
        border-radius: 12px !important;
        color: #EDE9FE !important;
        font-weight: 600 !important;
        transition: all 0.2s ease;
    }
    .stButton > button[kind="secondary"]:hover,
    .stDownloadButton > button:hover {
        background: rgba(124, 92, 252, 0.18) !important;
        border-color: #A78BFA !important;
        color: #FFFFFF !important;
    }

    /* Study Panel & Welcome Cards */
    .study-panel {
        background: linear-gradient(180deg, rgba(19, 25, 56, 0.92) 0%, rgba(12, 17, 39, 0.92) 100%);
        border: 1px solid rgba(167, 139, 250, 0.22);
        border-radius: 16px;
        padding: 1.15rem 1.25rem;
        box-shadow: 0 10px 26px rgba(0, 0, 0, 0.35);
        margin-bottom: 0.9rem;
    }
    .feature-card {
        background: linear-gradient(180deg, #131A3C 0%, #0D122C 100%);
        border: 1px solid rgba(167, 139, 250, 0.22);
        border-top: 3px solid var(--fc-accent, #7C5CFC);
        border-radius: 16px;
        padding: 1.1rem 1.15rem;
        height: 100%;
        box-shadow: 0 8px 22px rgba(0, 0, 0, 0.32);
    }
    .feature-icon {
        font-size: 1.45rem;
        margin-bottom: 0.45rem;
    }
    .feature-title {
        font-size: 1rem;
        font-weight: 700;
        color: #FFFFFF;
        margin-bottom: 0.25rem;
    }
    .feature-desc {
        font-size: 0.85rem;
        color: #94A3B8;
        line-height: 1.45;
    }

    /* KPI Metric Tiles */
    .kpi-tile {
        background: linear-gradient(180deg, #141B3E 0%, #0E132F 100%);
        border: 1px solid rgba(167, 139, 250, 0.22);
        border-top: 3px solid var(--kpi-accent, #7C5CFC);
        border-radius: 15px;
        padding: 0.9rem 1.05rem;
        box-shadow: 0 8px 22px rgba(0, 0, 0, 0.34);
    }
    .kpi-label {
        font-size: 0.77rem;
        font-weight: 600;
        color: #94A3B8;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }
    .kpi-value {
        font-size: 1.65rem;
        font-weight: 800;
        color: #FFFFFF;
        margin-top: 0.15rem;
        line-height: 1.2;
    }

    /* Summary Highlighter Hero Card */
    .summary-card {
        background: linear-gradient(135deg, rgba(24, 29, 64, 0.95) 0%, rgba(14, 19, 44, 0.95) 100%);
        border: 1px solid rgba(251, 191, 36, 0.32);
        border-left: 4px solid #F59E0B;
        border-radius: 16px;
        padding: 1.2rem 1.35rem;
        line-height: 1.75;
        font-size: 0.98rem;
        color: #E2E8F0;
        box-shadow: 0 10px 26px rgba(0, 0, 0, 0.32);
        margin-bottom: 1.15rem;
    }
    .summary-card[dir="rtl"] {
        border-left: 1px solid rgba(251, 191, 36, 0.32);
        border-right: 4px solid #F59E0B;
        text-align: right;
    }

    /* Key Concept Card */
    .concept-card {
        background: linear-gradient(180deg, #131A3D 0%, #0E1430 100%);
        border: 1px solid rgba(167, 139, 250, 0.25);
        border-radius: 14px;
        padding: 0.95rem 1.1rem;
        margin-bottom: 0.75rem;
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.28);
    }
    .concept-term {
        font-size: 0.96rem;
        font-weight: 700;
        color: #FBBF24;
        margin-bottom: 0.3rem;
    }
    .concept-exp {
        font-size: 0.89rem;
        color: #CBD5E1;
        line-height: 1.6;
    }

    /* Action Step Row */
    .step-row {
        display: flex;
        align-items: flex-start;
        gap: 12px;
        background: rgba(19, 26, 61, 0.75);
        border: 1px solid rgba(167, 139, 250, 0.18);
        border-radius: 12px;
        padding: 0.75rem 0.95rem;
        margin-bottom: 0.55rem;
    }
    .step-num {
        width: 26px;
        height: 26px;
        border-radius: 8px;
        background: rgba(124, 92, 252, 0.25);
        border: 1px solid rgba(167, 139, 250, 0.5);
        color: #DDD6FE;
        font-size: 0.80rem;
        font-weight: 800;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
    }
    .step-text {
        color: #E2E8F0;
        font-size: 0.92rem;
        line-height: 1.55;
        flex: 1;
    }

    /* Flashcard Answer Highlight */
    .fc-answer {
        background: rgba(16, 185, 129, 0.10);
        border: 1px solid rgba(16, 185, 129, 0.38);
        border-radius: 12px;
        padding: 0.85rem 1rem;
        color: #ECFDF5;
        line-height: 1.65;
        font-size: 0.94rem;
    }

    /* Quiz Question Card */
    .quiz-q-card {
        background: rgba(19, 26, 61, 0.72);
        border: 1px solid rgba(167, 139, 250, 0.22);
        border-radius: 14px;
        padding: 0.9rem 1.1rem;
        margin-bottom: 0.45rem;
    }
    .quiz-q-tag {
        display: inline-block;
        font-size: 0.72rem;
        font-weight: 700;
        padding: 0.18rem 0.55rem;
        border-radius: 999px;
        background: rgba(124, 92, 252, 0.22);
        border: 1px solid rgba(167, 139, 250, 0.4);
        color: #DDD6FE;
        margin-bottom: 0.35rem;
    }
    .quiz-q-text {
        font-size: 0.98rem;
        font-weight: 700;
        color: #FFFFFF;
        line-height: 1.5;
    }

    /* Video Thumbnail Preview Card */
    .thumb-card {
        background: #0F1533;
        border: 1px solid rgba(167, 139, 250, 0.32);
        border-radius: 14px;
        padding: 0.55rem;
        text-align: center;
    }
    .thumb-meta {
        font-size: 0.75rem;
        color: #94A3B8;
        margin-top: 0.35rem;
    }

    /* Expander Styling */
    [data-testid="stExpander"] {
        background: rgba(18, 24, 54, 0.85) !important;
        border: 1px solid rgba(167, 139, 250, 0.26) !important;
        border-radius: 14px !important;
        margin-bottom: 0.65rem !important;
    }

    /* Chat Message Polish */
    [data-testid="stChatMessage"] {
        background: rgba(18, 24, 54, 0.75) !important;
        border: 1px solid rgba(167, 139, 250, 0.18) !important;
        border-radius: 14px !important;
        padding: 0.8rem 1rem !important;
        margin-bottom: 0.65rem !important;
    }
</style>
""",
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def esc(text: object) -> str:
    return html.escape(str(text or ""))


def extract_video_id(url: str) -> str | None:
    try:
        parsed = urlparse(url.strip())
        host = (parsed.hostname or "").lower()
        if host.startswith("www."):
            host = host[4:]
        if host == "youtu.be":
            vid = parsed.path.lstrip("/").split("/")[0]
            return vid or None
        if host in ("youtube.com", "m.youtube.com", "music.youtube.com"):
            qs = parse_qs(parsed.query)
            if qs.get("v"):
                return qs["v"][0]
            parts = parsed.path.strip("/").split("/")
            if len(parts) >= 2 and parts[0] in ("shorts", "embed", "live", "v"):
                return parts[1]
    except Exception:
        return None
    return None


def api_headers(api_key: str) -> dict:
    return {
        "Authorization": f"Bearer {api_key.strip()}",
        "Content-Type": "application/json",
        "ngrok-skip-browser-warning": "true",
    }


def normalize_base_url(url: str) -> str:
    return url.strip().rstrip("/")


def study_kit_to_markdown(kit: dict, video_url: str | None = None) -> str:
    lines = [f"# {kit.get('title', 'Study Kit')}", ""]
    if video_url:
        lines += [f"**Source:** {video_url}", ""]
    lines += ["## Summary", kit.get("summary", ""), ""]

    concepts = kit.get("key_concepts", [])
    if concepts:
        lines.append("## Key Concepts")
        for c in concepts:
            lines.append(f"- **{c.get('term', '')}:** {c.get('explanation', '')}")
        lines.append("")

    steps = kit.get("action_steps", [])
    if steps:
        lines.append("## Action Steps")
        for i, s in enumerate(steps, 1):
            lines.append(f"{i}. {s}")
        lines.append("")

    flashcards = kit.get("flashcards", [])
    if flashcards:
        lines.append("## Flashcards")
        for i, fc in enumerate(flashcards, 1):
            lines.append(f"**Q{i}:** {fc.get('question', '')}  ")
            lines.append(f"**A{i}:** {fc.get('answer', '')}")
            lines.append("")

    quiz = kit.get("quiz", [])
    if quiz:
        lines.append("## Quiz (MCQ)")
        for i, q in enumerate(quiz, 1):
            lines.append(f"### {i}. {q.get('question', '')}")
            opts = q.get("options", [])
            correct_idx = q.get("correct_index", 0)
            for j, opt in enumerate(opts):
                mark = " ✅" if j == correct_idx else ""
                lines.append(f"- {opt}{mark}")
            if q.get("explanation"):
                lines.append(f"\n*Explanation:* {q['explanation']}")
            lines.append("")

    return "\n".join(lines)


def ask_backend_question(base_url: str, api_key: str, question: str, output_lang: str, top_k: int):
    st.session_state.chat_history.append({"role": "user", "content": question})
    with st.spinner("Searching FAISS index & generating tutor answer..."):
        try:
            res = requests.post(
                f"{base_url}/ask",
                headers=api_headers(api_key),
                json={
                    "session_id": st.session_state.session_id,
                    "question": question,
                    "language": output_lang,
                    "top_k": top_k,
                },
                timeout=120,
            )
            if res.status_code == 200:
                payload = res.json()
                st.session_state.chat_history.append(
                    {
                        "role": "assistant",
                        "content": payload.get("answer", ""),
                        "sources": payload.get("sources", []),
                    }
                )
            else:
                st.session_state.chat_history.append(
                    {
                        "role": "assistant",
                        "content": f"⚠️ API Error ({res.status_code}): {res.text}",
                        "sources": [],
                    }
                )
        except Exception as e:
            st.session_state.chat_history.append(
                {
                    "role": "assistant",
                    "content": f"⚠️ Request failed: {e}",
                    "sources": [],
                }
            )


# ---------------------------------------------------------------------------
# Session State Defaults
# ---------------------------------------------------------------------------
defaults = {
    "session_id": None,
    "study_kit": None,
    "meta": {},
    "chat_history": [],
    "quiz_checked": False,
    "conn_state": "idle",   # idle | ok | err
    "conn_msg": "Not tested yet — paste your ngrok URL and test.",
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v


# ---------------------------------------------------------------------------
# Sidebar (Brand Card + Connection + Study Settings)
# ---------------------------------------------------------------------------
CAP_SVG = (
    '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" '
    'xmlns="http://www.w3.org/2000/svg">'
    '<path d="M12 3L2 8.5L12 14L22 8.5L12 3Z" fill="#FFFFFF"/>'
    '<path d="M6 11.2V16.2C6 16.2 8.7 19 12 19C15.3 19 18 16.2 18 16.2V11.2L12 14.5L6 11.2Z" '
    'fill="#DDD6FE"/>'
    '<path d="M21 9V15.5" stroke="#FBBF24" stroke-width="2" stroke-linecap="round"/>'
    '<circle cx="21" cy="16.5" r="1.4" fill="#FBBF24"/>'
    '</svg>'
)

with st.sidebar:
    st.markdown(
        f"""
        <div class="sb-brand">
            <div class="sb-brand-row">
                <div class="sb-logo-dot">{CAP_SVG}</div>
                <div>
                    <div class="sb-brand-name">StudyKit AI</div>
                    <div class="sb-brand-sub">Mistral-Nemo · RAG · Quiz</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="sb-section-label">Backend Connection</div>', unsafe_allow_html=True)
    base_url_input = st.text_input(
        "Kaggle ngrok URL",
        value=os.getenv("NGROK_URL", ""),
        placeholder="https://xxxx.ngrok-free.app",
        help="Paste the Public URL printed by Cell 7 in kaggle_backend.ipynb",
    )
    api_key_input = st.text_input(
        "API Key",
        value=os.getenv("API_KEY", "secret123"),
        type="password",
        help="Must match API_KEY in kaggle_backend.ipynb",
    )

    if st.button("🔌 Test Connection", use_container_width=True):
        url = normalize_base_url(base_url_input)
        if not url:
            st.session_state.conn_state = "err"
            st.session_state.conn_msg = "Please enter your ngrok URL first."
        else:
            try:
                r = requests.get(
                    f"{url}/health",
                    headers={"ngrok-skip-browser-warning": "true"},
                    timeout=15,
                )
                if r.status_code == 200:
                    info = r.json()
                    model_short = str(info.get("model", "unknown")).split("/")[-1]
                    st.session_state.conn_state = "ok"
                    st.session_state.conn_msg = f"● Live & Ready · {model_short}"
                else:
                    st.session_state.conn_state = "err"
                    st.session_state.conn_msg = f"HTTP {r.status_code}: unable to reach backend."
            except Exception as e:
                st.session_state.conn_state = "err"
                st.session_state.conn_msg = f"Connection failed: {e}"

    status_class = {
        "ok": "sb-status-on",
        "err": "sb-status-err",
        "idle": "sb-status-idle",
    }[st.session_state.conn_state]
    st.markdown(
        f'<div class="sb-status {status_class}">{esc(st.session_state.conn_msg)}</div>',
        unsafe_allow_html=True,
    )

    st.divider()
    st.markdown('<div class="sb-section-label">Study Kit Settings</div>', unsafe_allow_html=True)
    output_lang = st.selectbox("Output Language", ["Arabic", "English"], index=0)
    num_flashcards = st.slider("Flashcards", min_value=3, max_value=10, value=5)
    num_quiz = st.slider("Quiz Questions", min_value=3, max_value=10, value=5)
    top_k = st.slider("RAG Sources per Answer", min_value=2, max_value=8, value=4)

    st.divider()
    st.caption("Tips Hindawi · Edrak for AI Challenge 2026")


# ---------------------------------------------------------------------------
# Hero Header
# ---------------------------------------------------------------------------
st.markdown(
    """
    <div class="hero-header">
        <div>
            <div class="hero-title">YouTube-to-<span>Study-Kit</span> Generator</div>
            <div class="hero-sub">
                Transform any lecture or tutorial into structured notes, active-recall flashcards,
                a graded MCQ quiz, and a source-grounded RAG tutor.
            </div>
        </div>
        <div class="hero-badge">
            <span class="hero-badge-dot"></span>
            LLM + RAG + Chaining
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# Input Section
# ---------------------------------------------------------------------------
input_tab_yt, input_tab_text = st.tabs(["📺 YouTube Lecture URL", "📝 Paste Notes / Upload TXT"])

gen_yt = False
gen_text = False
yt_url = ""
pasted_text = ""
uploaded = None

with input_tab_yt:
    col_url, col_thumb = st.columns([2.25, 1])
    with col_url:
        st.markdown(
            '<div class="study-panel">'
            '<strong style="color:#FFFFFF;font-size:0.95rem;">Paste any educational YouTube link</strong>'
            '<div style="color:#94A3B8;font-size:0.83rem;margin-top:2px;">'
            'Supports Arabic & English transcripts — lectures, tutorials, crash courses, or podcasts.'
            '</div></div>',
            unsafe_allow_html=True,
        )
        yt_url = st.text_input(
            "YouTube Video URL",
            placeholder="https://www.youtube.com/watch?v=...",
            label_visibility="collapsed",
        )
        gen_yt = st.button("🚀 Generate Complete Study Kit", type="primary", use_container_width=True)
    with col_thumb:
        vid = extract_video_id(yt_url) if yt_url else None
        if vid:
            st.markdown('<div class="thumb-card">', unsafe_allow_html=True)
            st.image(f"https://img.youtube.com/vi/{vid}/hqdefault.jpg", use_container_width=True)
            st.markdown(f'<div class="thumb-meta">Video ID: <code>{esc(vid)}</code></div></div>', unsafe_allow_html=True)
        else:
            st.markdown(
                """
                <div class="thumb-card" style="padding:1.6rem 1rem;">
                    <div style="font-size:2rem;margin-bottom:0.35rem;">🎬</div>
                    <div style="color:#CBD5E1;font-size:0.84rem;font-weight:600;">Video Preview</div>
                    <div class="thumb-meta">Paste a YouTube link to preview the thumbnail</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

with input_tab_text:
    uploaded = st.file_uploader("Upload a transcript or lecture notes (.txt)", type=["txt"])
    pasted_text = st.text_area(
        "Or paste lecture notes / transcript",
        height=150,
        placeholder="Paste your lecture transcript or study notes here...",
    )
    gen_text = st.button("🚀 Generate Study Kit from Notes", type="primary")


# ---------------------------------------------------------------------------
# Backend Requests
# ---------------------------------------------------------------------------
base_url = normalize_base_url(base_url_input)

if gen_yt:
    if not base_url:
        st.error("Please enter your Kaggle ngrok URL in the sidebar first.")
    elif not yt_url.strip():
        st.warning("Please paste a valid YouTube URL.")
    else:
        with st.spinner("Fetching transcript, indexing chunks in FAISS, and generating your Study Kit..."):
            try:
                res = requests.post(
                    f"{base_url}/process_youtube",
                    headers=api_headers(api_key_input),
                    json={
                        "url": yt_url.strip(),
                        "language": output_lang,
                        "num_flashcards": num_flashcards,
                        "num_quiz": num_quiz,
                    },
                    timeout=300,
                )
                if res.status_code == 200:
                    data = res.json()
                    st.session_state.session_id = data["session_id"]
                    st.session_state.study_kit = data["study_kit"]
                    st.session_state.meta = {
                        "video_id": data.get("video_id"),
                        "video_url": yt_url.strip(),
                        "num_chunks": data.get("num_chunks", 0),
                        "transcript_chars": data.get("transcript_chars", 0),
                        "language": output_lang,
                    }
                    st.session_state.chat_history = []
                    st.session_state.quiz_checked = False
                    st.session_state.conn_state = "ok"
                    st.session_state.conn_msg = "● Live & Ready · Connected"
                    st.success("✅ Study Kit generated successfully!")
                else:
                    st.error(f"API Error ({res.status_code}): {res.text}")
            except Exception as e:
                st.error(f"Request failed: {e}")

if gen_text:
    raw_text = ""
    if uploaded is not None:
        raw_text = uploaded.read().decode("utf-8", errors="ignore")
    elif pasted_text.strip():
        raw_text = pasted_text.strip()

    if not base_url:
        st.error("Please enter your Kaggle ngrok URL in the sidebar first.")
    elif len(raw_text) < 50:
        st.warning("Please upload a file or paste at least 50 characters.")
    else:
        with st.spinner("Indexing notes in FAISS and generating your Study Kit..."):
            try:
                res = requests.post(
                    f"{base_url}/process_text",
                    headers=api_headers(api_key_input),
                    json={
                        "text": raw_text,
                        "language": output_lang,
                        "num_flashcards": num_flashcards,
                        "num_quiz": num_quiz,
                    },
                    timeout=300,
                )
                if res.status_code == 200:
                    data = res.json()
                    st.session_state.session_id = data["session_id"]
                    st.session_state.study_kit = data["study_kit"]
                    st.session_state.meta = {
                        "video_id": None,
                        "video_url": None,
                        "num_chunks": data.get("num_chunks", 0),
                        "transcript_chars": data.get("transcript_chars", 0),
                        "language": output_lang,
                    }
                    st.session_state.chat_history = []
                    st.session_state.quiz_checked = False
                    st.session_state.conn_state = "ok"
                    st.session_state.conn_msg = "● Live & Ready · Connected"
                    st.success("✅ Study Kit generated successfully!")
                else:
                    st.error(f"API Error ({res.status_code}): {res.text}")
            except Exception as e:
                st.error(f"Request failed: {e}")


# ---------------------------------------------------------------------------
# Welcome Empty State (looks polished before any video is processed)
# ---------------------------------------------------------------------------
kit = st.session_state.study_kit
if not kit:
    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
    w1, w2, w3 = st.columns(3)
    with w1:
        st.markdown(
            """
            <div class="feature-card" style="--fc-accent:#F59E0B;">
                <div class="feature-icon">📌</div>
                <div class="feature-title">Smart Summary & Concepts</div>
                <div class="feature-desc">
                    Turns long lectures into a highlighted overview, structured key concept cards,
                    and actionable study takeaways.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with w2:
        st.markdown(
            """
            <div class="feature-card" style="--fc-accent:#7C5CFC;">
                <div class="feature-icon">🃏</div>
                <div class="feature-title">Flashcards & Graded Quiz</div>
                <div class="feature-desc">
                    Practice active recall with flip-open Q&A flashcards and test yourself with
                    instant MCQ scoring and explanations.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with w3:
        st.markdown(
            """
            <div class="feature-card" style="--fc-accent:#10B981;">
                <div class="feature-icon">💬</div>
                <div class="feature-title">Ask the Video (RAG Tutor)</div>
                <div class="feature-desc">
                    Chat directly with the lecture using FAISS retrieval — every answer shows the
                    exact transcript chunks it used.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        """
        <div class="study-panel" style="margin-top:1rem;">
            <strong style="color:#FBBF24;">Quick Start</strong>
            <span style="color:#94A3B8;margin-left:10px;font-size:0.9rem;">
                1. Start <code>kaggle_backend.ipynb</code> on Kaggle GPU &nbsp;→&nbsp;
                2. Paste the <strong>ngrok URL</strong> in the sidebar &nbsp;→&nbsp;
                3. Drop any YouTube URL above and click <strong>Generate Complete Study Kit</strong>.
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# Results Dashboard
# ---------------------------------------------------------------------------
else:
    meta = st.session_state.meta
    is_rtl = str(meta.get("language", output_lang)).lower().startswith("ar")
    dir_attr = 'dir="rtl"' if is_rtl else 'dir="ltr"'

    concepts = kit.get("key_concepts", [])
    steps = kit.get("action_steps", [])
    flashcards = kit.get("flashcards", [])
    quiz = kit.get("quiz", [])

    st.divider()

    # Title + Export Bar
    hdr_col, dl1, dl2 = st.columns([2.4, 0.8, 0.8])
    with hdr_col:
        st.markdown(
            f'<div style="font-size:1.55rem;font-weight:800;color:#FFFFFF;" {dir_attr}>'
            f'📚 {esc(kit.get("title", "Study Kit"))}</div>'
            f'<div style="font-size:0.86rem;color:#94A3B8;margin-top:2px;">'
            f'Indexed <strong>{meta.get("num_chunks", 0)}</strong> FAISS chunks '
            f'({meta.get("transcript_chars", 0):,} characters)</div>',
            unsafe_allow_html=True,
        )
    with dl1:
        md_content = study_kit_to_markdown(kit, meta.get("video_url"))
        st.download_button(
            "⬇️ Markdown (.md)",
            data=md_content.encode("utf-8"),
            file_name="study_kit.md",
            mime="text/markdown",
            use_container_width=True,
        )
    with dl2:
        st.download_button(
            "⬇️ JSON (.json)",
            data=json.dumps(kit, ensure_ascii=False, indent=2).encode("utf-8"),
            file_name="study_kit.json",
            mime="application/json",
            use_container_width=True,
        )

    # KPI Metric Row
    st.markdown("<div style='height:0.6rem'></div>", unsafe_allow_html=True)
    k1, k2, k3, k4 = st.columns(4)
    kpi_items = [
        (k1, "Key Concepts", len(concepts), "#F59E0B"),
        (k2, "Flashcards", len(flashcards), "#7C5CFC"),
        (k3, "Quiz Questions", len(quiz), "#10B981"),
        (k4, "FAISS Chunks", meta.get("num_chunks", 0), "#38BDF8"),
    ]
    for col, label, val, accent in kpi_items:
        with col:
            st.markdown(
                f"""
                <div class="kpi-tile" style="--kpi-accent:{accent};">
                    <div class="kpi-label">{label}</div>
                    <div class="kpi-value">{val}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

    # Main Study Tabs
    tab_summary, tab_flashcards, tab_quiz, tab_chat = st.tabs(
        ["📌 Summary & Concepts", "🃏 Flashcards", "✅ Interactive Quiz", "💬 Ask the Video (RAG)"]
    )

    # --- Tab 1: Summary & Concepts ---
    with tab_summary:
        st.markdown("#### 📝 Lesson Overview")
        st.markdown(
            f'<div class="summary-card" {dir_attr}>{esc(kit.get("summary", "No summary returned."))}</div>',
            unsafe_allow_html=True,
        )

        if concepts:
            st.markdown("#### 🔑 Key Concepts")
            c_left, c_right = st.columns(2)
            for idx, c in enumerate(concepts):
                target = c_left if idx % 2 == 0 else c_right
                with target:
                    st.markdown(
                        f"""
                        <div class="concept-card" {dir_attr}>
                            <div class="concept-term">{esc(c.get("term", ""))}</div>
                            <div class="concept-exp">{esc(c.get("explanation", ""))}</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

        if steps:
            st.markdown("#### 🎯 Action Steps & Study Takeaways")
            for i, s in enumerate(steps, 1):
                st.markdown(
                    f"""
                    <div class="step-row" {dir_attr}>
                        <div class="step-num">{i}</div>
                        <div class="step-text">{esc(s)}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    # --- Tab 2: Flashcards ---
    with tab_flashcards:
        if not flashcards:
            st.info("No flashcards were parsed for this run. Try regenerating.")
        else:
            st.caption("Active recall mode: try answering in your head before opening each card.")
            for i, fc in enumerate(flashcards, 1):
                with st.expander(f"🃏 Card {i:02d} — {fc.get('question', '')}"):
                    st.markdown(
                        f'<div class="fc-answer" {dir_attr}><strong>Answer:</strong> {esc(fc.get("answer", ""))}</div>',
                        unsafe_allow_html=True,
                    )

    # --- Tab 3: Interactive Quiz ---
    with tab_quiz:
        if not quiz:
            st.info("No quiz questions were parsed for this run. Try regenerating.")
        else:
            user_answers = {}
            for i, q in enumerate(quiz):
                st.markdown(
                    f"""
                    <div class="quiz-q-card" {dir_attr}>
                        <div class="quiz-q-tag">Question {i + 1} of {len(quiz)}</div>
                        <div class="quiz-q-text">{esc(q.get("question", ""))}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                options = q.get("options", [])
                user_answers[i] = st.radio(
                    f"Select answer for Q{i + 1}",
                    options=options,
                    index=None,
                    key=f"quiz_q_{i}_{st.session_state.session_id}",
                    label_visibility="collapsed",
                )
                st.write("")

            col_check, col_reset = st.columns([1.2, 3.8])
            with col_check:
                if st.button("📊 Check Answers", type="primary", use_container_width=True):
                    st.session_state.quiz_checked = True
            with col_reset:
                if st.session_state.quiz_checked and st.button("🔄 Hide Feedback"):
                    st.session_state.quiz_checked = False
                    st.rerun()

            if st.session_state.quiz_checked:
                score = 0
                st.markdown("#### 📋 Quiz Results")
                for i, q in enumerate(quiz):
                    options = q.get("options", [])
                    correct_idx = q.get("correct_index", 0)
                    correct_ans = options[correct_idx] if 0 <= correct_idx < len(options) else ""
                    chosen = user_answers.get(i)
                    if chosen == correct_ans:
                        score += 1
                        st.success(f"Q{i + 1}: Correct! ✅ — {q.get('explanation', '')}")
                    else:
                        st.error(
                            f"Q{i + 1}: Incorrect. Correct answer: **{correct_ans}** — "
                            f"{q.get('explanation', '')}"
                        )
                pct = score / len(quiz) if quiz else 0
                st.progress(pct)
                if pct >= 0.8:
                    st.success(f"### 🏆 Score: {score} / {len(quiz)} ({int(pct * 100)}%) — Excellent mastery!")
                elif pct >= 0.5:
                    st.warning(f"### 👍 Score: {score} / {len(quiz)} ({int(pct * 100)}%) — Good start, review the flashcards!")
                else:
                    st.info(f"### 📖 Score: {score} / {len(quiz)} ({int(pct * 100)}%) — Re-read the Summary tab and try again.")

    # --- Tab 4: RAG Q&A Chat ---
    with tab_chat:
        st.caption("Ask anything about the lecture — answers are grounded strictly in the FAISS vector index.")

        # Quick starter prompts
        if is_rtl:
            starters = [
                "إيه أهم فكرة في الفيديو ده؟",
                "اشرحلي أصعب نقطة بأسلوب مبسط",
                "إيه الخطوات العملية اللي اتقالت؟",
            ]
        else:
            starters = [
                "What is the single main takeaway?",
                "Explain the hardest concept simply",
                "List the practical steps mentioned",
            ]

        sc1, sc2, sc3 = st.columns(3)
        clicked_starter = None
        for col, s_q in zip((sc1, sc2, sc3), starters):
            with col:
                if st.button(s_q, key=f"starter_{s_q}", use_container_width=True):
                    clicked_starter = s_q

        if clicked_starter:
            if not base_url:
                st.error("Please enter your Kaggle ngrok URL in the sidebar first.")
            elif not st.session_state.session_id:
                st.warning("Process a video or text first.")
            else:
                ask_backend_question(base_url, api_key_input, clicked_starter, output_lang, top_k)

        for msg in st.session_state.chat_history:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])
                if msg.get("sources"):
                    with st.expander(f"📄 Retrieved Transcript Sources ({len(msg['sources'])})"):
                        for j, src in enumerate(msg["sources"], 1):
                            st.markdown(f"**Chunk {j}** · relevance score: `{src.get('score')}`")
                            st.caption(src.get("text", ""))

        question = st.chat_input("Ask a question about this video...")
        if question:
            if not base_url:
                st.error("Please enter your Kaggle ngrok URL in the sidebar first.")
            elif not st.session_state.session_id:
                st.warning("Process a video or text first.")
            else:
                ask_backend_question(base_url, api_key_input, question, output_lang, top_k)
                st.rerun()
