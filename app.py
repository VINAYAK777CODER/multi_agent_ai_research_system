import streamlit as st
import time
from pipeline import run_research_pipeline

# ==============================
# Page Config
# ==============================
st.set_page_config(
    page_title="Multi-Agent Research System",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==============================
# Custom CSS
# ==============================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@300;400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"] {
    background-color: #0a0a0f;
    color: #e8e6f0;
    font-family: 'DM Mono', monospace;
}

[data-testid="stAppViewContainer"] {
    background: radial-gradient(ellipse at 20% 20%, #1a0a2e 0%, #0a0a0f 50%),
                radial-gradient(ellipse at 80% 80%, #0d1a2e 0%, transparent 60%);
    min-height: 100vh;
}

/* Hide default streamlit elements */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stDecoration"] { display: none; }

/* Hero */
.hero {
    text-align: center;
    padding: 3rem 0 2rem 0;
}
.hero-badge {
    display: inline-block;
    background: linear-gradient(135deg, #7c3aed22, #2563eb22);
    border: 1px solid #7c3aed55;
    color: #a78bfa;
    font-family: 'DM Mono', monospace;
    font-size: 0.7rem;
    letter-spacing: 0.2em;
    padding: 0.3rem 1rem;
    border-radius: 2px;
    margin-bottom: 1.2rem;
    text-transform: uppercase;
}
.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.2rem, 5vw, 3.8rem);
    font-weight: 800;
    line-height: 1.1;
    background: linear-gradient(135deg, #ffffff 0%, #a78bfa 50%, #60a5fa 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.8rem;
}
.hero-sub {
    color: #6b7280;
    font-size: 0.85rem;
    letter-spacing: 0.05em;
    font-family: 'DM Mono', monospace;
}

/* Pipeline steps indicator */
.steps-row {
    display: flex;
    justify-content: center;
    align-items: center;
    gap: 0;
    margin: 2rem auto 2.5rem auto;
    max-width: 700px;
}
.step-item {
    display: flex;
    flex-direction: column;
    align-items: center;
    flex: 1;
}
.step-dot {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    border: 2px solid #2d2d3a;
    background: #12121a;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.75rem;
    color: #4b5563;
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    transition: all 0.3s;
}
.step-dot.active {
    border-color: #7c3aed;
    background: linear-gradient(135deg, #7c3aed33, #2563eb33);
    color: #a78bfa;
    box-shadow: 0 0 16px #7c3aed44;
}
.step-dot.done {
    border-color: #059669;
    background: #05966922;
    color: #34d399;
}
.step-label {
    font-size: 0.62rem;
    color: #4b5563;
    margin-top: 0.4rem;
    text-align: center;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}
.step-line {
    flex: 1;
    height: 1px;
    background: #2d2d3a;
    margin-bottom: 1.4rem;
}

/* Input area */
.input-wrapper {
    max-width: 680px;
    margin: 0 auto 2rem auto;
}

/* Streamlit input override */
[data-testid="stTextInput"] > div > div > input {
    background: #12121a !important;
    border: 1px solid #2d2d3a !important;
    border-radius: 4px !important;
    color: #e8e6f0 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.9rem !important;
    padding: 0.8rem 1rem !important;
    transition: border-color 0.2s !important;
}
[data-testid="stTextInput"] > div > div > input:focus {
    border-color: #7c3aed !important;
    box-shadow: 0 0 0 3px #7c3aed22 !important;
}
[data-testid="stTextInput"] label {
    color: #9ca3af !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.75rem !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
}

/* Button */
[data-testid="stButton"] > button {
    background: linear-gradient(135deg, #7c3aed, #2563eb) !important;
    color: white !important;
    border: none !important;
    border-radius: 4px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.85rem !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
    padding: 0.7rem 2rem !important;
    width: 100% !important;
    transition: opacity 0.2s, transform 0.1s !important;
}
[data-testid="stButton"] > button:hover {
    opacity: 0.88 !important;
    transform: translateY(-1px) !important;
}
[data-testid="stButton"] > button:active {
    transform: translateY(0px) !important;
}

/* Result cards */
.result-card {
    background: #12121a;
    border: 1px solid #2d2d3a;
    border-radius: 6px;
    padding: 1.5rem;
    margin-bottom: 1.2rem;
    position: relative;
    overflow: hidden;
}
.result-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
}
.card-search::before  { background: linear-gradient(90deg, #7c3aed, #2563eb); }
.card-scrape::before  { background: linear-gradient(90deg, #2563eb, #0891b2); }
.card-report::before  { background: linear-gradient(90deg, #059669, #0891b2); }
.card-critic::before  { background: linear-gradient(90deg, #d97706, #dc2626); }

.card-header {
    display: flex;
    align-items: center;
    gap: 0.7rem;
    margin-bottom: 1rem;
}
.card-icon {
    font-size: 1.1rem;
}
.card-title {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 0.85rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #e8e6f0;
}
.card-step {
    margin-left: auto;
    font-size: 0.65rem;
    color: #4b5563;
    letter-spacing: 0.15em;
    text-transform: uppercase;
}
.card-body {
    color: #9ca3af;
    font-size: 0.82rem;
    line-height: 1.7;
    white-space: pre-wrap;
    word-break: break-word;
}

/* Score badge */
.score-badge {
    display: inline-block;
    background: linear-gradient(135deg, #d9770622, #dc262622);
    border: 1px solid #d9770644;
    color: #fbbf24;
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    font-size: 1.3rem;
    padding: 0.4rem 1.2rem;
    border-radius: 4px;
    margin-bottom: 1rem;
}

/* Status messages */
.status-running {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    color: #a78bfa;
    font-size: 0.8rem;
    letter-spacing: 0.05em;
    padding: 0.6rem 0;
}
.pulse {
    width: 8px; height: 8px;
    border-radius: 50%;
    background: #7c3aed;
    animation: pulse 1.2s infinite;
    flex-shrink: 0;
}
@keyframes pulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.4; transform: scale(0.7); }
}

/* Error */
.error-box {
    background: #1a0a0a;
    border: 1px solid #dc262644;
    border-radius: 4px;
    padding: 0.8rem 1rem;
    color: #f87171;
    font-size: 0.78rem;
    margin-top: 0.5rem;
}

/* Divider */
.divider {
    border: none;
    border-top: 1px solid #1e1e2e;
    margin: 2rem 0;
}

/* Streamlit spinner override */
[data-testid="stSpinner"] { color: #a78bfa !important; }

/* Column padding */
[data-testid="column"] { padding: 0 0.5rem; }
</style>
""", unsafe_allow_html=True)


# ==============================
# Hero Section
# ==============================
st.markdown("""
<div class="hero">
    <div class="hero-badge">🔬 Powered by Langchain + Groq</div>
    <div class="hero-title">Multi-Agent Research System</div>
    <div class="hero-sub">search → scrape → write → critique &nbsp;|&nbsp; fully automated</div>
</div>
""", unsafe_allow_html=True)


# ==============================
# Pipeline Steps Indicator
# ==============================
def render_steps(active=0, done=set()):
    steps = ["Search", "Scrape", "Write", "Critique"]
    icons  = ["🔍", "📄", "✍️", "🧠"]
    html = '<div class="steps-row">'
    for i, (label, icon) in enumerate(zip(steps, icons)):
        css = "done" if i in done else ("active" if i == active else "")
        html += f'<div class="step-item"><div class="step-dot {css}">{icon if css=="done" else i+1}</div><div class="step-label">{label}</div></div>'
        if i < len(steps) - 1:
            html += '<div class="step-line"></div>'
    html += '</div>'
    return html

steps_placeholder = st.empty()
steps_placeholder.markdown(render_steps(active=-1), unsafe_allow_html=True)


# ==============================
# Input
# ==============================
st.markdown('<div class="input-wrapper">', unsafe_allow_html=True)
col1, col2 = st.columns([4, 1])
with col1:
    topic = st.text_input("Research Topic", placeholder="e.g. quantum computing, black holes, electric vehicles...")
with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    run_btn = st.button("▶ Run")
st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)


# ==============================
# Run Pipeline
# ==============================
if run_btn:
    if not topic.strip():
        st.warning("Please enter a research topic first.")
    else:
        done_steps = set()

        # Placeholders for each card
        search_ph  = st.empty()
        scrape_ph  = st.empty()
        report_ph  = st.empty()
        critic_ph  = st.empty()

        # ---------- Step 1: Search ----------
        steps_placeholder.markdown(render_steps(active=0, done=done_steps), unsafe_allow_html=True)
        search_ph.markdown("""
        <div class="result-card card-search">
            <div class="card-header">
                <span class="card-icon">🔍</span>
                <span class="card-title">Search Agent</span>
                <span class="card-step">Step 01</span>
            </div>
            <div class="status-running"><div class="pulse"></div> Searching the web...</div>
        </div>""", unsafe_allow_html=True)

        search_results = ""
        try:
            from agents import build_search_agent
            search_agent = build_search_agent()
            result = search_agent.invoke({
                "messages": [("user", f"Search for '{topic}'. Use a short query of 3-5 words only. Do not expand the query.")]
            })
            search_results = result["messages"][-1].content
            search_ph.markdown(f"""
            <div class="result-card card-search">
                <div class="card-header">
                    <span class="card-icon">🔍</span>
                    <span class="card-title">Search Agent</span>
                    <span class="card-step">Step 01 ✓</span>
                </div>
                <div class="card-body">{search_results}</div>
            </div>""", unsafe_allow_html=True)
        except Exception as e:
            search_results = "Search failed."
            search_ph.markdown(f"""
            <div class="result-card card-search">
                <div class="card-header">
                    <span class="card-icon">🔍</span>
                    <span class="card-title">Search Agent</span>
                    <span class="card-step">Step 01</span>
                </div>
                <div class="error-box">❌ {str(e)}</div>
            </div>""", unsafe_allow_html=True)

        done_steps.add(0)

        # ---------- Step 2: Scrape ----------
        time.sleep(5)
        steps_placeholder.markdown(render_steps(active=1, done=done_steps), unsafe_allow_html=True)
        scrape_ph.markdown("""
        <div class="result-card card-scrape">
            <div class="card-header">
                <span class="card-icon">📄</span>
                <span class="card-title">Reader Agent</span>
                <span class="card-step">Step 02</span>
            </div>
            <div class="status-running"><div class="pulse"></div> Scraping top resources...</div>
        </div>""", unsafe_allow_html=True)

        research = ""
        try:
            from agents import build_reader_agent
            reader_agent = build_reader_agent()
            result = reader_agent.invoke({
                "messages": [("user", f"""Based on the following search results about '{topic}',
Pick the most relevant URL and scrape it for deeper, high-quality content.
Instructions:
- Choose the most useful and reliable link
- Use the scraping tool to extract detailed information
- Focus on meaningful content (ignore ads, navigation, etc.)
Search Results:
{search_results[:800]}
""")]
            })
            research = result["messages"][-1].content
            scrape_ph.markdown(f"""
            <div class="result-card card-scrape">
                <div class="card-header">
                    <span class="card-icon">📄</span>
                    <span class="card-title">Reader Agent</span>
                    <span class="card-step">Step 02 ✓</span>
                </div>
                <div class="card-body">{research}</div>
            </div>""", unsafe_allow_html=True)
        except Exception as e:
            research = "Scraping failed."
            scrape_ph.markdown(f"""
            <div class="result-card card-scrape">
                <div class="card-header">
                    <span class="card-icon">📄</span>
                    <span class="card-title">Reader Agent</span>
                    <span class="card-step">Step 02</span>
                </div>
                <div class="error-box">❌ {str(e)}</div>
            </div>""", unsafe_allow_html=True)

        done_steps.add(1)

        # ---------- Step 3: Write ----------
        time.sleep(5)
        steps_placeholder.markdown(render_steps(active=2, done=done_steps), unsafe_allow_html=True)
        report_ph.markdown("""
        <div class="result-card card-report">
            <div class="card-header">
                <span class="card-icon">✍️</span>
                <span class="card-title">Writer</span>
                <span class="card-step">Step 03</span>
            </div>
            <div class="status-running"><div class="pulse"></div> Drafting the report...</div>
        </div>""", unsafe_allow_html=True)

        report = ""
        try:
            from agents import writer_chain
            research_combined = f"SEARCH RESULTS:\n{search_results}\n\nDETAILED SCRAPED CONTENT:\n{research}"
            report = writer_chain.invoke({"topic": topic, "research": research_combined})
            report_ph.markdown(f"""
            <div class="result-card card-report">
                <div class="card-header">
                    <span class="card-icon">✍️</span>
                    <span class="card-title">Generated Report</span>
                    <span class="card-step">Step 03 ✓</span>
                </div>
                <div class="card-body">{report}</div>
            </div>""", unsafe_allow_html=True)
        except Exception as e:
            report = "Report generation failed."
            report_ph.markdown(f"""
            <div class="result-card card-report">
                <div class="card-header">
                    <span class="card-icon">✍️</span>
                    <span class="card-title">Writer</span>
                    <span class="card-step">Step 03</span>
                </div>
                <div class="error-box">❌ {str(e)}</div>
            </div>""", unsafe_allow_html=True)

        done_steps.add(2)

        # ---------- Step 4: Critic ----------
        time.sleep(5)
        steps_placeholder.markdown(render_steps(active=3, done=done_steps), unsafe_allow_html=True)
        critic_ph.markdown("""
        <div class="result-card card-critic">
            <div class="card-header">
                <span class="card-icon">🧠</span>
                <span class="card-title">Critic</span>
                <span class="card-step">Step 04</span>
            </div>
            <div class="status-running"><div class="pulse"></div> Reviewing the report...</div>
        </div>""", unsafe_allow_html=True)

        try:
            from agents import critic_chain
            feedback = critic_chain.invoke({"report": report})

            # Try to extract score for badge
            score_line = ""
            for line in feedback.split("\n"):
                if line.strip().lower().startswith("score"):
                    score_line = line.strip()
                    break
            score_badge = f'<div class="score-badge">{score_line}</div>' if score_line else ""

            critic_ph.markdown(f"""
            <div class="result-card card-critic">
                <div class="card-header">
                    <span class="card-icon">🧠</span>
                    <span class="card-title">Critic Review</span>
                    <span class="card-step">Step 04 ✓</span>
                </div>
                {score_badge}
                <div class="card-body">{feedback}</div>
            </div>""", unsafe_allow_html=True)
        except Exception as e:
            critic_ph.markdown(f"""
            <div class="result-card card-critic">
                <div class="card-header">
                    <span class="card-icon">🧠</span>
                    <span class="card-title">Critic</span>
                    <span class="card-step">Step 04</span>
                </div>
                <div class="error-box">❌ {str(e)}</div>
            </div>""", unsafe_allow_html=True)

        done_steps.add(3)
        steps_placeholder.markdown(render_steps(active=-1, done=done_steps), unsafe_allow_html=True)
        st.success("✅ Research pipeline complete!")