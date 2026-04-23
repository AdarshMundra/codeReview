import streamlit as st

from src.reviewer import review_code

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="AI Code Reviewer",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── CSS — works for both light & dark mode via CSS variables ──────────────────
st.markdown("""
<style>
/* ── Google Font ── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

/* ── Root tokens ── */
:root {
    --accent:        #6C63FF;
    --accent-light:  #EDE9FF;
    --accent-dark:   #4B44CC;

    --sev-high-bg:   #FFF0F0;
    --sev-high-bd:   #E53E3E;
    --sev-med-bg:    #FFFBEB;
    --sev-med-bd:    #D69E2E;
    --sev-low-bg:    #F0FFF4;
    --sev-low-bd:    #38A169;

    --score-good:    #D1FAE5;
    --score-mid:     #FEF9C3;
    --score-bad:     #FEE2E2;
    --score-txt-good:#065F46;
    --score-txt-mid: #92400E;
    --score-txt-bad: #991B1B;
}

/* Dark mode token overrides */
[data-theme="dark"] {
    --sev-high-bg:   #2D1515;
    --sev-high-bd:   #FC8181;
    --sev-med-bg:    #2D2410;
    --sev-med-bd:    #F6AD55;
    --sev-low-bg:    #0F2D1A;
    --sev-low-bd:    #68D391;

    --score-good:    #064E3B;
    --score-mid:     #78350F;
    --score-bad:     #7F1D1D;
    --score-txt-good:#6EE7B7;
    --score-txt-mid: #FDE68A;
    --score-txt-bad: #FCA5A5;
}

/* ── Global font ── */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* ── Hide Streamlit branding ── */
#MainMenu, footer, header { visibility: hidden; }

/* ── App top padding ── */
.block-container { padding-top: 2rem; padding-bottom: 2rem; }

/* ── Hero header ── */
.hero {
    text-align: center;
    padding: 2rem 1rem 1.5rem;
    margin-bottom: 1.5rem;
}
.hero h1 {
    font-size: 2.6rem;
    font-weight: 700;
    background: linear-gradient(135deg, #6C63FF 0%, #A78BFA 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.4rem;
}
.hero p {
    font-size: 1.05rem;
    opacity: 0.65;
    margin: 0;
}

/* ── Section cards ── */
.card {
    border-radius: 14px;
    padding: 1.4rem 1.6rem;
    margin-bottom: 1rem;
    border: 1px solid rgba(108,99,255,0.15);
}

/* ── Score badge ── */
.score-wrap {
    display: flex;
    align-items: center;
    gap: 1rem;
    padding: 1rem 1.4rem;
    border-radius: 14px;
    margin-bottom: 1.2rem;
    border: 1.5px solid rgba(108,99,255,0.2);
}
.score-circle {
    min-width: 72px;
    height: 72px;
    border-radius: 50%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    flex-shrink: 0;
}
.score-circle .num  { font-size: 1.8rem; line-height: 1; }
.score-circle .den  { font-size: 0.7rem; opacity: 0.7;  }
.score-body h3 { margin: 0 0 0.25rem; font-size: 1rem; font-weight: 600; }
.score-body p  { margin: 0; font-size: 0.9rem; opacity: 0.75; line-height: 1.5; }

/* ── Stat pills row ── */
.stats-row {
    display: flex;
    gap: 0.6rem;
    flex-wrap: wrap;
    margin-bottom: 1.2rem;
}
.stat-pill {
    display: flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.35rem 0.85rem;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 600;
    border: 1.5px solid;
}
.pill-bug  { background:#FFF0F0; border-color:#E53E3E; color:#9B2C2C; }
.pill-sec  { background:#FFF0F0; border-color:#E53E3E; color:#9B2C2C; }
.pill-qual { background:#EEF2FF; border-color:#6C63FF; color:#4338CA; }
.pill-perf { background:#F0FFF4; border-color:#38A169; color:#276749; }

[data-theme="dark"] .pill-bug,
[data-theme="dark"] .pill-sec  { background:#2D1515; color:#FCA5A5; }
[data-theme="dark"] .pill-qual { background:#1E1B4B; color:#A5B4FC; }
[data-theme="dark"] .pill-perf { background:#0F2D1A; color:#6EE7B7; }

/* ── Section heading ── */
.section-heading {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    font-size: 1rem;
    font-weight: 700;
    margin: 1.2rem 0 0.6rem;
    padding-bottom: 0.4rem;
    border-bottom: 2px solid rgba(108,99,255,0.2);
}

/* ── Issue cards ── */
.issue-card {
    padding: 0.75rem 1rem;
    border-radius: 10px;
    margin-bottom: 0.55rem;
    border-left: 4px solid;
    font-size: 0.88rem;
    line-height: 1.55;
}
.issue-card .ic-label {
    font-weight: 700;
    font-size: 0.75rem;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    margin-bottom: 0.25rem;
}
.issue-card .ic-text  { margin-bottom: 0.25rem; }
.issue-card .ic-fix   { font-style: italic; opacity: 0.8; }
.ic-line { opacity: 0.55; font-size: 0.78rem; margin-left: 0.4rem; }

.sev-high   { background:var(--sev-high-bg); border-color:var(--sev-high-bd); }
.sev-medium { background:var(--sev-med-bg);  border-color:var(--sev-med-bd);  }
.sev-low    { background:var(--sev-low-bg);  border-color:var(--sev-low-bd);  }

/* ── Code editor textarea ── */
.stTextArea textarea {
    font-family: 'JetBrains Mono', 'Courier New', monospace !important;
    font-size: 13.5px !important;
    line-height: 1.65 !important;
    border-radius: 10px !important;
}

/* ── Divider ── */
hr { margin: 1rem 0; opacity: 0.2; }

/* ── Theme toggle button ── */
.stButton > button {
    border-radius: 10px;
    font-weight: 600;
    transition: all 0.2s;
}

/* ── Sidebar theme panel ── */
.theme-panel {
    padding: 1rem;
    border-radius: 12px;
    text-align: center;
    font-size: 0.9rem;
}

/* ── No-issues badge ── */
.all-good {
    text-align: center;
    padding: 1.5rem;
    border-radius: 12px;
    background: var(--sev-low-bg);
    border: 1.5px solid var(--sev-low-bd);
    color: var(--score-txt-good);
    font-weight: 600;
    font-size: 1rem;
    margin-top: 0.5rem;
}
</style>
""", unsafe_allow_html=True)

# ── Sample snippets ───────────────────────────────────────────────────────────
SAMPLES = {
    "Select a sample…": "",
    "Login function (SQL injection)": """\
import sqlite3

def login(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username='" + username + "' AND password='" + password + "'"
    cursor.execute(query)
    user = cursor.fetchone()
    if user:
        return True
    return False
""",
    "File reader (error handling)": """\
def read_config(path):
    f = open(path)
    data = f.read()
    import json
    config = json.loads(data)
    return config["settings"]
""",
    "List processing (O(n²) performance)": """\
def find_duplicates(items):
    duplicates = []
    for i in range(len(items)):
        for j in range(len(items)):
            if i != j and items[i] == items[j]:
                if items[i] not in duplicates:
                    duplicates.append(items[i])
    return duplicates
""",
}


# ── Helpers ───────────────────────────────────────────────────────────────────
def score_color(score: int) -> tuple[str, str]:
    """Return (background, text) CSS color vars based on score."""
    if score >= 8:
        return "var(--score-good)", "var(--score-txt-good)"
    if score >= 5:
        return "var(--score-mid)", "var(--score-txt-mid)"
    return "var(--score-bad)", "var(--score-txt-bad)"


def score_label(score: int) -> str:
    if score >= 9:
        return "Excellent"
    if score >= 7:
        return "Good"
    if score >= 5:
        return "Average"
    if score >= 3:
        return "Poor"
    return "Critical"


def render_results(result: dict):
    score = result.get("score", 0)
    summary = result.get("summary", "")
    bugs     = result.get("bugs", [])
    security = result.get("security", [])
    quality  = result.get("quality", [])
    perf     = result.get("performance", [])
    improved = result.get("improved_code", "")

    bg, fg = score_color(score)
    label  = score_label(score)

    # ── Score card ──
    st.markdown(f"""
    <div class="score-wrap">
        <div class="score-circle" style="background:{bg}; color:{fg};">
            <span class="num">{score}</span>
            <span class="den">/10</span>
        </div>
        <div class="score-body">
            <h3>{label} Code</h3>
            <p>{summary}</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Stats pills ──
    total = len(bugs) + len(security) + len(quality) + len(perf)
    st.markdown(f"""
    <div class="stats-row">
        <span class="stat-pill pill-bug">🐛 {len(bugs)} Bug{'s' if len(bugs)!=1 else ''}</span>
        <span class="stat-pill pill-sec">🔒 {len(security)} Security</span>
        <span class="stat-pill pill-qual">✨ {len(quality)} Quality</span>
        <span class="stat-pill pill-perf">⚡ {len(perf)} Performance</span>
    </div>
    """, unsafe_allow_html=True)

    if total == 0:
        st.markdown('<div class="all-good">✅ No issues found — your code looks great!</div>',
                    unsafe_allow_html=True)
    else:
        sections = [
            ("🐛", "Bugs",        bugs),
            ("🔒", "Security",    security),
            ("✨", "Code Quality", quality),
            ("⚡", "Performance", perf),
        ]
        for icon, title, issues in sections:
            if not issues:
                continue
            count = len(issues)
            st.markdown(f"""
            <div class="section-heading">
                {icon} {title}
                <span style="font-size:0.8rem;opacity:0.6;font-weight:500;margin-left:auto">
                    {count} issue{'s' if count != 1 else ''}
                </span>
            </div>""", unsafe_allow_html=True)
            for issue in issues:
                sev  = issue.get("severity", "low")
                line = issue.get("line")
                line_badge = f'<span class="ic-line">line {line}</span>' if line else ""
                st.markdown(f"""
                <div class="issue-card sev-{sev}">
                    <div class="ic-label">{sev.upper()}{line_badge}</div>
                    <div class="ic-text">{issue.get('issue','')}</div>
                    <div class="ic-fix">💡 {issue.get('fix','')}</div>
                </div>""", unsafe_allow_html=True)

    # ── Improved code ──
    if improved:
        st.markdown("---")
        st.markdown('<div class="section-heading">🛠️ Improved Code</div>', unsafe_allow_html=True)
        st.code(improved, language="python")
        st.download_button(
            label="⬇️  Download improved_code.py",
            data=improved,
            file_name="improved_code.py",
            mime="text/plain",
            use_container_width=True,
        )


# ── Hero header ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <h1>🔍 AI Code Reviewer</h1>
    <p>Instant Python code analysis powered by GPT-4o — bugs, security, quality &amp; performance</p>
</div>
""", unsafe_allow_html=True)

# ── Theme toggle in top-right ─────────────────────────────────────────────────
_, toggle_col = st.columns([8, 1])
with toggle_col:
    dark = st.toggle("🌙", value=False, help="Toggle dark mode")

if dark:
    st.markdown("""
    <script>
        document.documentElement.setAttribute('data-theme','dark');
    </script>
    <style>
    :root {
        --sev-high-bg:#2D1515; --sev-high-bd:#FC8181;
        --sev-med-bg:#2D2410;  --sev-med-bd:#F6AD55;
        --sev-low-bg:#0F2D1A;  --sev-low-bd:#68D391;
        --score-good:#064E3B;  --score-mid:#78350F;  --score-bad:#7F1D1D;
        --score-txt-good:#6EE7B7; --score-txt-mid:#FDE68A; --score-txt-bad:#FCA5A5;
    }
    .stApp { background-color: #0F0F1A !important; color: #E2E8F0 !important; }
    .block-container { background-color: #0F0F1A !important; }
    .pill-bug, .pill-sec  { background:#2D1515 !important; color:#FCA5A5 !important; }
    .pill-qual { background:#1E1B4B !important; color:#A5B4FC !important; }
    .pill-perf { background:#0F2D1A !important; color:#6EE7B7 !important; }
    .all-good  { color:#6EE7B7 !important; }
    .hero p    { color:#A0AEC0 !important; }
    .section-heading { border-color: rgba(108,99,255,0.35) !important; }
    textarea   { background-color: #1A1A2E !important; color: #E2E8F0 !important; }
    </style>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
    <script>
        document.documentElement.setAttribute('data-theme','light');
    </script>
    """, unsafe_allow_html=True)

st.markdown("<br/>", unsafe_allow_html=True)

# ── Two-column layout ─────────────────────────────────────────────────────────
col_left, col_right = st.columns([1, 1], gap="large")

with col_left:
    st.markdown("#### 📝 Your Code")

    sample_key = st.selectbox(
        "Load a sample snippet:",
        list(SAMPLES.keys()),
        label_visibility="collapsed",
    )
    default_code = SAMPLES[sample_key]

    code = st.text_area(
        "code_input",
        value=default_code,
        height=440,
        placeholder="# Paste your Python code here…\ndef hello():\n    print('Hello, world!')",
        label_visibility="collapsed",
    )

    c1, c2 = st.columns([3, 1])
    with c1:
        review_btn = st.button("🚀  Review Code", type="primary", use_container_width=True)
    with c2:
        clear_btn = st.button("🗑️  Clear", use_container_width=True)

    if clear_btn:
        st.session_state.pop("result", None)
        st.rerun()

with col_right:
    st.markdown("#### 📊 Review Results")

    if review_btn:
        if not code.strip():
            st.warning("⚠️ Please paste some Python code first.")
        else:
            with st.spinner("Analyzing with GPT-4o…"):
                try:
                    result = review_code(code)
                    st.session_state["result"] = result
                except ValueError as e:
                    st.error(str(e))
                except Exception as e:
                    st.error(f"Review failed: {e}")

    if "result" in st.session_state:
        render_results(st.session_state["result"])
    else:
        st.markdown("""
        <div style="
            text-align:center;
            padding: 3.5rem 2rem;
            opacity: 0.4;
            border: 2px dashed rgba(108,99,255,0.3);
            border-radius: 14px;
            margin-top: 0.5rem;
        ">
            <div style="font-size:3rem">🤖</div>
            <div style="font-size:1rem;margin-top:0.75rem;font-weight:500">
                Results will appear here<br/>after you click Review Code
            </div>
        </div>
        """, unsafe_allow_html=True)
