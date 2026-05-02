import streamlit as st
import sys
import io

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Deep Research Agent",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Global CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=JetBrains+Mono:wght@400;500&family=DM+Sans:wght@300;400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"] {
    background: #0a0a0f !important;
    color: #e8e4dc !important;
    font-family: 'DM Sans', sans-serif !important;
}
[data-testid="stAppViewContainer"] {
    background:
        radial-gradient(ellipse 80% 50% at 20% 10%, rgba(255,160,60,0.07) 0%, transparent 60%),
        radial-gradient(ellipse 60% 40% at 80% 80%, rgba(255,90,50,0.05) 0%, transparent 50%),
        #0a0a0f !important;
}
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stDecoration"] { display: none; }
[data-testid="stSidebar"], section[data-testid="stSidebar"] { display: none; }

.block-container { max-width: 960px !important; padding: 3rem 2rem !important; margin: 0 auto !important; }

.hero-wrap { text-align: center; padding: 2.5rem 0 1rem; margin-bottom: 2.5rem; border-bottom: 1px solid rgba(255,160,60,0.15); }
.hero-label { font-family: 'JetBrains Mono', monospace; font-size: 0.7rem; letter-spacing: 0.25em; color: #ff9a2e; text-transform: uppercase; margin-bottom: 0.75rem; }
.hero-title { font-family: 'Playfair Display', serif; font-size: clamp(2.6rem, 6vw, 4.2rem); font-weight: 900; line-height: 1.05; background: linear-gradient(135deg, #fff5e8 30%, #ff9a2e 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; margin: 0 0 0.6rem; }
.hero-sub { font-size: 1rem; color: rgba(232,228,220,0.5); font-weight: 300; }

.input-card { background: rgba(255,255,255,0.03); border: 1px solid rgba(255,160,60,0.2); border-radius: 16px; padding: 2rem; margin-bottom: 2rem; }

[data-testid="stTextInput"] input { background: rgba(255,255,255,0.04) !important; border: 1px solid rgba(255,160,60,0.3) !important; border-radius: 10px !important; color: #e8e4dc !important; font-family: 'DM Sans', sans-serif !important; font-size: 1rem !important; padding: 0.75rem 1rem !important; }
[data-testid="stTextInput"] input:focus { border-color: #ff9a2e !important; box-shadow: 0 0 0 3px rgba(255,154,46,0.1) !important; }
[data-testid="stTextInput"] label { color: rgba(232,228,220,0.6) !important; font-size: 0.82rem !important; font-family: 'JetBrains Mono', monospace !important; letter-spacing: 0.08em !important; }

[data-testid="stButton"] > button { background: linear-gradient(135deg, #ff9a2e, #ff5a32) !important; color: #0a0a0f !important; border: none !important; border-radius: 10px !important; padding: 0.7rem 2.2rem !important; font-family: 'DM Sans', sans-serif !important; font-weight: 500 !important; font-size: 0.95rem !important; width: 100% !important; }
[data-testid="stButton"] > button:hover { opacity: 0.88 !important; transform: translateY(-1px) !important; }

.step-card { background: rgba(255,255,255,0.025); border: 1px solid rgba(255,255,255,0.07); border-radius: 14px; padding: 1.5rem 1.75rem; margin-bottom: 1.25rem; }
.step-card.active { border-color: rgba(255,154,46,0.5); background: rgba(255,154,46,0.04); }
.step-card.done { border-color: rgba(100,220,130,0.35); background: rgba(100,220,130,0.03); }
.step-header { display: flex; align-items: center; gap: 0.85rem; margin-bottom: 0.4rem; }
.step-number { font-family: 'JetBrains Mono', monospace; font-size: 0.68rem; letter-spacing: 0.12em; color: rgba(232,228,220,0.35); text-transform: uppercase; }
.step-icon { font-size: 1.1rem; }
.step-title { font-family: 'Playfair Display', serif; font-size: 1.05rem; font-weight: 700; color: #e8e4dc; }
.step-desc { font-size: 0.83rem; color: rgba(232,228,220,0.45); line-height: 1.55; }
.step-badge { margin-left: auto; font-size: 0.7rem; font-family: 'JetBrains Mono', monospace; letter-spacing: 0.08em; border-radius: 20px; padding: 0.2rem 0.65rem; }
.badge-running { background: rgba(255,154,46,0.15); color: #ff9a2e; border: 1px solid rgba(255,154,46,0.35); }
.badge-done    { background: rgba(100,220,130,0.12); color: #64dc82; border: 1px solid rgba(100,220,130,0.3); }
.badge-waiting { background: rgba(255,255,255,0.05); color: rgba(232,228,220,0.3); border: 1px solid rgba(255,255,255,0.08); }

.result-label { font-family: 'JetBrains Mono', monospace; font-size: 0.68rem; letter-spacing: 0.18em; text-transform: uppercase; color: #ff9a2e; margin-bottom: 0.75rem; }
.result-box { background: rgba(255,255,255,0.025); border: 1px solid rgba(255,255,255,0.08); border-radius: 12px; padding: 1.4rem 1.6rem; font-size: 0.88rem; line-height: 1.75; color: rgba(232,228,220,0.82); white-space: pre-wrap; word-break: break-word; }
.result-box.report { border-color: rgba(255,154,46,0.2); background: rgba(255,154,46,0.03); font-size: 0.93rem; }
.result-box.critic { border-color: rgba(100,220,130,0.2); background: rgba(100,220,130,0.03); }

.fancy-divider { border: none; height: 1px; background: linear-gradient(to right, transparent, rgba(255,154,46,0.2), transparent); margin: 2.5rem 0; }

.error-box { background: rgba(255,70,70,0.07); border: 1px solid rgba(255,70,70,0.3); border-radius: 12px; padding: 1.2rem 1.5rem; color: #ff8080; font-size: 0.82rem; font-family: 'JetBrains Mono', monospace; margin-top: 1.5rem; white-space: pre-wrap; word-break: break-word; }

.stProgress > div > div > div { background: linear-gradient(to right, #ff9a2e, #ff5a32) !important; }
::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-thumb { background: rgba(255,154,46,0.3); border-radius: 3px; }
</style>
""", unsafe_allow_html=True)


# ── Step metadata ─────────────────────────────────────────────────────────────
STEPS = [
    ("01", "🔍", "Search Agent", "Finding recent, reliable sources across the web"),
    ("02", "📄", "Reader Agent", "Scraping & extracting deeper content from top URLs"),
    ("03", "✍️",  "Writer Chain", "Synthesising research into a structured report"),
    ("04", "🧐", "Critic Chain", "Reviewing and scoring the report for quality"),
]


# ── Helpers ───────────────────────────────────────────────────────────────────
def build_steps_html(active_step: int, done_steps: set) -> str:
    html = ""
    for i, (num, icon, title, desc) in enumerate(STEPS, start=1):
        if i in done_steps:
            css   = "done"
            badge = '<span class="step-badge badge-done">✓ done</span>'
        elif i == active_step:
            css   = "active"
            badge = '<span class="step-badge badge-running">● running</span>'
        else:
            css   = ""
            badge = '<span class="step-badge badge-waiting">waiting</span>'

        html += f"""
        <div class="step-card {css}">
            <div class="step-header">
                <span class="step-icon">{icon}</span>
                <div>
                    <div class="step-number">STEP {num}</div>
                    <div class="step-title">{title}</div>
                </div>
                {badge}
            </div>
            <div class="step-desc">{desc}</div>
        </div>"""
    return html


def extract_text(val) -> str:
    if val is None:
        return ""
    if hasattr(val, "content"):
        return str(val.content)
    return str(val)


# ── Session state ─────────────────────────────────────────────────────────────
for key, default in [("result", None), ("running", False), ("error", None)]:
    if key not in st.session_state:
        st.session_state[key] = default


# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-wrap">
    <div class="hero-label">AI Research Pipeline</div>
    <div class="hero-title">Deep Research<br>Agent</div>
    <div class="hero-sub">Search → Scrape → Write → Critique, end-to-end</div>
</div>
""", unsafe_allow_html=True)


# ── Input ─────────────────────────────────────────────────────────────────────
st.markdown('<div class="input-card">', unsafe_allow_html=True)
topic = st.text_input(
    "RESEARCH TOPIC",
    placeholder="e.g. Latest advances in quantum error correction",
    disabled=st.session_state.running,
)
run_btn = st.button(
    "Run Research Pipeline →",
    disabled=st.session_state.running or not (topic or "").strip(),
)
st.markdown('</div>', unsafe_allow_html=True)


# ── Pipeline execution ────────────────────────────────────────────────────────
if run_btn and topic.strip():
    st.session_state.running = True
    st.session_state.result  = None
    st.session_state.error   = None

    st.markdown('<hr class="fancy-divider">', unsafe_allow_html=True)

    steps_ph  = st.empty()
    progress  = st.progress(0)
    status_ph = st.empty()

    def set_status(msg: str, color: str = "#ff9a2e"):
        status_ph.markdown(
            f'<span style="font-family:\'JetBrains Mono\',monospace;'
            f'font-size:0.75rem;color:{color};">{msg}</span>',
            unsafe_allow_html=True,
        )

    # Intercept pipeline print() calls to advance step cards in real time
    class StepInterceptor(io.StringIO):
        def __init__(self, orig):
            super().__init__()
            self.orig       = orig
            self.active     = 1
            self.done_steps : set = set()

        def _advance(self, new_step: int, prog: int, msg: str):
            if new_step > self.active:
                self.done_steps.add(self.active)
                self.active = new_step
                steps_ph.markdown(build_steps_html(self.active, self.done_steps), unsafe_allow_html=True)
                progress.progress(prog)
                set_status(msg)

        def write(self, s: str):
            self.orig.write(s)
            low = s.lower()
            if "reader agent" in low:
                self._advance(2, 35, "● Reader agent scraping URLs…")
            elif "writer" in low:
                self._advance(3, 60, "● Writer drafting report…")
            elif "critic" in low:
                self._advance(4, 82, "● Critic reviewing report…")

        def flush(self):
            self.orig.flush()

    # Show step 1 as active immediately
    steps_ph.markdown(build_steps_html(1, set()), unsafe_allow_html=True)
    progress.progress(8)
    set_status("● Search agent gathering sources…")

    orig_stdout = sys.stdout
    sys.stdout  = StepInterceptor(orig_stdout)

    try:
        # ✅ Call your working pipeline directly — no message type issues
        from pipeline import run_research_pipeline
        state = run_research_pipeline(topic)

        sys.stdout = orig_stdout
        steps_ph.markdown(build_steps_html(5, {1, 2, 3, 4}), unsafe_allow_html=True)
        progress.progress(100)
        set_status("✓ Pipeline complete", color="#64dc82")

        st.session_state.result = state
        st.session_state.error  = None

    except Exception:
        sys.stdout = orig_stdout
        import traceback
        st.session_state.error = traceback.format_exc()

    finally:
        sys.stdout = orig_stdout
        st.session_state.running = False


# ── Error ─────────────────────────────────────────────────────────────────────
if st.session_state.error:
    st.markdown(
        f'<div class="error-box">⚠ {st.session_state.error}</div>',
        unsafe_allow_html=True,
    )


# ── Results ───────────────────────────────────────────────────────────────────
if st.session_state.result:
    r = st.session_state.result
    st.markdown('<hr class="fancy-divider">', unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["📋 Report", "🔍 Sources", "🧐 Critique"])

    with tab1:
        st.markdown('<div class="result-label">Final Research Report</div>', unsafe_allow_html=True)
        report_text = extract_text(r.get("report", ""))
        st.markdown(f'<div class="result-box report">{report_text}</div>', unsafe_allow_html=True)

    with tab2:
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown('<div class="result-label">Search Results</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="result-box">{extract_text(r.get("search_result",""))[:3000]}</div>', unsafe_allow_html=True)
        with col_b:
            st.markdown('<div class="result-label">Scraped Content</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="result-box">{extract_text(r.get("scraped_content",""))[:3000]}</div>', unsafe_allow_html=True)

    with tab3:
        st.markdown('<div class="result-label">Critic Feedback</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="result-box critic">{extract_text(r.get("feedback",""))}</div>', unsafe_allow_html=True)

    st.markdown('<hr class="fancy-divider">', unsafe_allow_html=True)
    st.download_button(
        label="⬇ Download Report as .txt",
        data=extract_text(r.get("report", "")),
        file_name=f"research_{topic[:30].replace(' ', '_')}.txt",
        mime="text/plain",
    )


# ── Idle: pipeline overview ───────────────────────────────────────────────────
if not st.session_state.running and not st.session_state.result and not st.session_state.error:
    st.markdown('<hr class="fancy-divider">', unsafe_allow_html=True)
    st.markdown(
        '<div style="margin-bottom:1rem;font-family:\'JetBrains Mono\',monospace;'
        'font-size:0.68rem;letter-spacing:0.18em;text-transform:uppercase;'
        'color:rgba(232,228,220,0.35);">Pipeline Overview</div>',
        unsafe_allow_html=True,
    )
    OVERVIEW = [
        ("01", "🔍", "Search Agent",  "Dispatches queries to the web and gathers reliable, recent sources on your topic."),
        ("02", "📄", "Reader Agent",  "Selects the most relevant URLs and deep-scrapes their content for rich detail."),
        ("03", "✍️",  "Writer Chain",  "Synthesises search results and scraped content into a well-structured report."),
        ("04", "🧐", "Critic Chain",  "Independently reviews the report, flags weaknesses, and scores quality."),
    ]
    for num, icon, title, desc in OVERVIEW:
        st.markdown(f"""
        <div class="step-card">
            <div class="step-header">
                <span class="step-icon">{icon}</span>
                <div>
                    <div class="step-number">STEP {num}</div>
                    <div class="step-title">{title}</div>
                </div>
                <span class="step-badge badge-waiting">ready</span>
            </div>
            <div class="step-desc">{desc}</div>
        </div>
        """, unsafe_allow_html=True)