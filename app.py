import streamlit as st
from groq import Groq
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from fuzzywuzzy import fuzz
import time
import re

# ─────────────────────────────────────────────
#  CONFIGURATION — Paste your Groq API Key here
# ─────────────────────────────────────────────
GROQ_API_KEY = "XXXXXXXXXXXXXXXXXXXX"
client = Groq(api_key=GROQ_API_KEY)

# ─────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="AI Visibility Intelligence Platform",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ─────────────────────────────────────────────
#  CUSTOM CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Outfit:wght@300;400;600;700;800&display=swap');

* { box-sizing: border-box; }

html, body, [class*="css"] {
    font-family: 'Outfit', sans-serif;
    background-color: #0a0a0f;
    color: #e8e8f0;
}

.stApp {
    background: linear-gradient(135deg, #0a0a0f 0%, #0f0f1a 50%, #0a0a0f 100%);
    min-height: 100vh;
}

.hero-header {
    text-align: center;
    padding: 3rem 1rem 2rem;
    position: relative;
}
.hero-header::before {
    content: '';
    position: absolute;
    top: 0; left: 50%;
    transform: translateX(-50%);
    width: 600px; height: 200px;
    background: radial-gradient(ellipse, rgba(99,102,241,0.15) 0%, transparent 70%);
    pointer-events: none;
}
.hero-title {
    font-size: 3rem;
    font-weight: 800;
    letter-spacing: -1px;
    background: linear-gradient(135deg, #a78bfa, #60a5fa, #34d399);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0;
    line-height: 1.1;
}
.hero-sub {
    font-size: 1.1rem;
    color: #6b7280;
    margin-top: 0.6rem;
    font-weight: 300;
    letter-spacing: 2px;
    text-transform: uppercase;
}
.hero-badge {
    display: inline-block;
    background: rgba(99,102,241,0.15);
    border: 1px solid rgba(99,102,241,0.3);
    color: #a78bfa;
    font-size: 0.7rem;
    font-family: 'Space Mono', monospace;
    letter-spacing: 3px;
    text-transform: uppercase;
    padding: 4px 14px;
    border-radius: 20px;
    margin-bottom: 1.2rem;
}

.glass-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
    padding: 1.8rem;
    margin-bottom: 1.2rem;
    backdrop-filter: blur(10px);
    transition: border-color 0.3s;
}
.glass-card:hover {
    border-color: rgba(99,102,241,0.3);
}

.score-ring-container {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 1.5rem;
}
.score-number {
    font-size: 5rem;
    font-weight: 800;
    font-family: 'Space Mono', monospace;
    line-height: 1;
}
.score-label {
    font-size: 0.75rem;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: #6b7280;
    margin-top: 0.4rem;
}
.score-rating {
    font-size: 1.1rem;
    font-weight: 600;
    margin-top: 0.8rem;
    padding: 4px 16px;
    border-radius: 20px;
}

.factor-row { margin: 1rem 0; }
.factor-label {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 6px;
    font-size: 0.85rem;
}
.factor-name { color: #d1d5db; font-weight: 600; }
.factor-score {
    font-family: 'Space Mono', monospace;
    font-size: 0.8rem;
    color: #a78bfa;
}
.bar-bg {
    height: 8px;
    background: rgba(255,255,255,0.06);
    border-radius: 4px;
    overflow: hidden;
}
.bar-fill {
    height: 100%;
    border-radius: 4px;
}

.response-box {
    background: rgba(0,0,0,0.3);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 12px;
    padding: 1.2rem 1.4rem;
    font-size: 0.88rem;
    line-height: 1.7;
    color: #9ca3af;
    max-height: 220px;
    overflow-y: auto;
    font-family: 'Space Mono', monospace;
}
.highlight-brand {
    background: rgba(167,139,250,0.25);
    color: #c4b5fd;
    padding: 1px 4px;
    border-radius: 4px;
    font-weight: 700;
    border: 1px solid rgba(167,139,250,0.4);
}

.rec-item {
    display: flex;
    gap: 1rem;
    align-items: flex-start;
    padding: 1rem 1.2rem;
    background: rgba(255,255,255,0.02);
    border: 1px solid rgba(255,255,255,0.06);
    border-left: 3px solid #6366f1;
    border-radius: 0 10px 10px 0;
    margin-bottom: 0.8rem;
    font-size: 0.88rem;
    line-height: 1.6;
    color: #d1d5db;
}
.rec-icon { font-size: 1.2rem; flex-shrink: 0; }

.stTextInput > div > div > input {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 10px !important;
    color: #e8e8f0 !important;
    font-family: 'Outfit', sans-serif !important;
    padding: 0.7rem 1rem !important;
}
.stTextInput > div > div > input:focus {
    border-color: rgba(99,102,241,0.5) !important;
    box-shadow: 0 0 0 2px rgba(99,102,241,0.1) !important;
}
.stTextInput > label {
    color: #9ca3af !important;
    font-size: 0.8rem !important;
    letter-spacing: 1px !important;
    text-transform: uppercase !important;
    font-weight: 600 !important;
}

.stButton > button {
    background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.7rem 2.5rem !important;
    font-family: 'Outfit', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    letter-spacing: 1px !important;
    width: 100% !important;
    box-shadow: 0 4px 15px rgba(99,102,241,0.3) !important;
}
.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 20px rgba(99,102,241,0.4) !important;
}

.section-title {
    font-size: 0.7rem;
    font-family: 'Space Mono', monospace;
    letter-spacing: 3px;
    text-transform: uppercase;
    color: #6366f1;
    margin-bottom: 1rem;
    display: flex;
    align-items: center;
    gap: 8px;
}
.section-title::after {
    content: '';
    flex: 1;
    height: 1px;
    background: rgba(99,102,241,0.2);
}

.stat-box {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 12px;
    padding: 1.2rem;
    text-align: center;
}
.stat-value {
    font-size: 2rem;
    font-weight: 800;
    font-family: 'Space Mono', monospace;
    color: #a78bfa;
}
.stat-desc {
    font-size: 0.75rem;
    color: #6b7280;
    margin-top: 4px;
    text-transform: uppercase;
    letter-spacing: 1px;
}

hr { border-color: rgba(255,255,255,0.06) !important; }
#MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  CORE FUNCTIONS
# ─────────────────────────────────────────────

def query_llm(prompt: str) -> str:
    """Query Groq API using Llama3 and return the response text."""
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=1024
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"ERROR: {str(e)}"


def detect_entity(response_text: str, brand_name: str) -> dict:
    """Detect brand mentions using exact + fuzzy matching."""
    response_lower = response_text.lower()
    brand_lower = brand_name.lower()

    exact_count = response_lower.count(brand_lower)

    words = response_text.split()
    brand_words = brand_name.split()
    window_size = len(brand_words)
    fuzzy_matches = 0
    best_fuzzy_score = 0

    for i in range(len(words) - window_size + 1):
        window = " ".join(words[i:i + window_size])
        score = fuzz.ratio(window.lower(), brand_lower)
        if score > best_fuzzy_score:
            best_fuzzy_score = score
        if score >= 80 and window.lower() != brand_lower:
            fuzzy_matches += 1

    total_mentions = exact_count + fuzzy_matches
    is_mentioned = exact_count > 0 or best_fuzzy_score >= 80

    first_pos = response_lower.find(brand_lower)
    if first_pos == -1 and best_fuzzy_score >= 80:
        first_pos = len(response_text) // 2

    return {
        "mentioned": is_mentioned,
        "exact_count": exact_count,
        "fuzzy_matches": fuzzy_matches,
        "total_mentions": total_mentions,
        "first_position": first_pos,
        "response_length": len(response_text),
        "fuzzy_score": best_fuzzy_score
    }


def calculate_mention_rate(entity_data: dict) -> int:
    """Factor 1 — Mention Rate: max 40 marks."""
    if not entity_data["mentioned"]:
        return 0
    elif entity_data["total_mentions"] >= 2:
        return 40
    else:
        return 20


def calculate_position_score(entity_data: dict) -> int:
    """Factor 2 — Position Score: max 25 marks."""
    if not entity_data["mentioned"] or entity_data["first_position"] == -1:
        return 0
    ratio = entity_data["first_position"] / max(entity_data["response_length"], 1)
    if ratio <= 0.30:
        return 25
    elif ratio <= 0.60:
        return 15
    else:
        return 8


def calculate_sentiment_score(response_text: str, brand_name: str) -> tuple:
    """Factor 3 — Sentiment Score: max 25 marks. Returns (score, label)."""
    analyzer = SentimentIntensityAnalyzer()
    sentences = re.split(r'[.!?]', response_text)
    brand_sentences = [s for s in sentences if brand_name.lower() in s.lower()]

    if not brand_sentences:
        return 0, "Not Mentioned"

    target = max(brand_sentences, key=len)
    scores = analyzer.polarity_scores(target)
    compound = scores["compound"]

    if compound >= 0.05:
        return 25, "Positive"
    elif compound <= -0.05:
        return 3, "Negative"
    else:
        return 12, "Neutral"


def calculate_relevance_score(response_text: str, query: str, brand_name: str) -> int:
    """Factor 4 — Contextual Relevance: max 10 marks."""
    keywords = [w.lower() for w in query.split() if len(w) > 3]
    response_lower = response_text.lower()
    sentences = re.split(r'[.!?]', response_text)
    brand_sentences = [s for s in sentences if brand_name.lower() in s.lower()]

    if not brand_sentences:
        return 0

    matched_keywords = sum(1 for kw in keywords if kw in response_lower)
    ratio = matched_keywords / max(len(keywords), 1)

    if ratio >= 0.5:
        return 10
    elif ratio >= 0.25:
        return 5
    else:
        return 0


def get_score_style(score: int) -> tuple:
    """Returns (color, rating label, emoji) based on score."""
    if score <= 20:
        return "#ef4444", "CRITICAL", "🔴"
    elif score <= 40:
        return "#f97316", "POOR", "🟠"
    elif score <= 60:
        return "#eab308", "AVERAGE", "🟡"
    elif score <= 80:
        return "#22c55e", "GOOD", "🟢"
    else:
        return "#6366f1", "EXCELLENT", "🟣"


def generate_recommendations(mention_score, position_score, sentiment_score,
                              relevance_score, sentiment_label, brand_name, query):
    """Generate specific actionable recommendations based on scores."""
    recs = []

    if mention_score == 0:
        recs.append({
            "icon": "🚨",
            "text": f"Zero Visibility Alert: '{brand_name}' does not appear in AI responses for this query at all. "
                    f"Publish detailed, authoritative content specifically about '{query}' on your website. "
                    f"Ensure your brand is mentioned on Wikipedia, news articles, and high-authority review platforms "
                    f"so AI models can discover and reference you."
        })

    if position_score <= 8 and mention_score > 0:
        recs.append({
            "icon": "📍",
            "text": f"Late Mention Problem: Your brand appears too late in AI responses — later mentions receive "
                    f"less trust and attention. Build domain authority by getting '{brand_name}' featured prominently "
                    f"in top-ranking articles, directories, and educational platforms."
        })

    if sentiment_score <= 12 and mention_score > 0:
        if sentiment_label == "Negative":
            recs.append({
                "icon": "⚠️",
                "text": f"Negative Sentiment Detected: AI models are mentioning '{brand_name}' with negative context. "
                        f"Identify and address the source of negative information — negative reviews or outdated articles. "
                        f"Actively publish positive case studies, success stories, and testimonials."
            })
        else:
            recs.append({
                "icon": "💡",
                "text": f"Neutral Tone: '{brand_name}' is mentioned without enthusiasm. Enrich your online presence "
                        f"with specific achievements, awards, rankings, and strong endorsements. "
                        f"More positive content online leads to more positive AI responses."
            })

    if relevance_score <= 5 and mention_score > 0:
        recs.append({
            "icon": "🎯",
            "text": f"Context Mismatch: '{brand_name}' is mentioned but not in the right context for this query. "
                    f"Create targeted content that directly addresses '{query}' so AI models correctly associate "
                    f"your brand with this topic."
        })

    if not recs:
        recs.append({
            "icon": "✅",
            "text": f"Strong Performance: '{brand_name}' has good AI visibility for this query. "
                    f"Continue publishing fresh, authoritative content. Monitor competitors regularly. "
                    f"Expand to related query variations to capture more AI search traffic."
        })

    return recs


def highlight_brand_in_text(text: str, brand: str) -> str:
    """Wrap brand mentions in highlight spans."""
    pattern = re.compile(re.escape(brand), re.IGNORECASE)
    return pattern.sub(
        lambda m: f'<span class="highlight-brand">{m.group()}</span>',
        text
    )


# ─────────────────────────────────────────────
#  UI — HEADER
# ─────────────────────────────────────────────

st.markdown("""
<div class="hero-header">
    <div class="hero-badge">JIS IdeaJam 2026 · PS-22</div>
    <h1 class="hero-title">AI Visibility Intelligence</h1>
    <p class="hero-sub">Track · Score · Improve · LLM Brand Presence</p>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  INPUT SECTION
# ─────────────────────────────────────────────

st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown('<div class="section-title">⚡ Analyze Brand</div>', unsafe_allow_html=True)

col1, col2 = st.columns([1, 1])
with col1:
    brand_name = st.text_input(
        "Brand / Entity Name",
        placeholder="e.g. JIS University",
        help="Enter the brand, college, or entity you want to track"
    )
with col2:
    query = st.text_input(
        "Search Query",
        placeholder="e.g. best engineering colleges in West Bengal",
        help="Enter the query a user might type into ChatGPT or an AI chatbot"
    )

col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 1])
with col_btn2:
    analyze_clicked = st.button("🔍  Run Visibility Analysis")

st.markdown('</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  ANALYSIS ENGINE
# ─────────────────────────────────────────────

if analyze_clicked:
    if not brand_name.strip():
        st.error("Please enter a brand name.")
    elif not query.strip():
        st.error("Please enter a search query.")
    else:
        # Step 1: Query Groq LLM
        with st.spinner("Querying AI (Llama3 via Groq)..."):
            prompt = (
                f"You are a helpful assistant. Answer this question as you normally would, "
                f"providing a comprehensive and informative response:\n\n{query}\n\n"
                f"Please provide a detailed, helpful answer mentioning specific brands, "
                f"institutions, or entities where relevant."
            )
            response_text = query_llm(prompt)

        if response_text.startswith("ERROR:"):
            st.error(f"API Error: {response_text}")
            st.info("Please check your Groq API key in line 11 of app.py and make sure you ran: pip install groq")
        else:
            # Step 2: Process NLP
            with st.spinner("Detecting entity mentions..."):
                entity_data = detect_entity(response_text, brand_name)
                time.sleep(0.3)

            with st.spinner("Calculating visibility scores..."):
                mention_score = calculate_mention_rate(entity_data)
                position_score = calculate_position_score(entity_data)
                sentiment_score, sentiment_label = calculate_sentiment_score(response_text, brand_name)
                relevance_score = calculate_relevance_score(response_text, query, brand_name)
                total_score = mention_score + position_score + sentiment_score + relevance_score
                time.sleep(0.3)

            with st.spinner("Generating recommendations..."):
                recommendations = generate_recommendations(
                    mention_score, position_score, sentiment_score,
                    relevance_score, sentiment_label, brand_name, query
                )
                time.sleep(0.2)

            # ─── RESULTS ───
            score_color, score_rating, score_emoji = get_score_style(total_score)

            st.markdown("---")

            # Row 1: Score + Factor Bars
            left_col, right_col = st.columns([1, 2])

            with left_col:
                if total_score <= 20:
                    rgba = '239,68,68'
                elif total_score <= 40:
                    rgba = '249,115,22'
                elif total_score <= 60:
                    rgba = '234,179,8'
                elif total_score <= 80:
                    rgba = '34,197,94'
                else:
                    rgba = '99,102,241'

                st.markdown(f"""
                <div class="glass-card score-ring-container">
                    <div class="section-title" style="justify-content:center">Visibility Score</div>
                    <div class="score-number" style="color:{score_color}">{total_score}</div>
                    <div class="score-label">out of 100</div>
                    <div class="score-rating" style="background:rgba({rgba},0.15);
                         color:{score_color}; border:1px solid {score_color}40; margin-top:0.8rem;
                         padding:4px 16px; border-radius:20px; font-weight:600;">
                        {score_emoji} {score_rating}
                    </div>
                </div>
                """, unsafe_allow_html=True)

            with right_col:
                st.markdown('<div class="glass-card">', unsafe_allow_html=True)
                st.markdown('<div class="section-title">Factor Breakdown</div>', unsafe_allow_html=True)

                factors = [
                    ("Mention Rate", mention_score, 40, "#a78bfa"),
                    ("Position Score", position_score, 25, "#60a5fa"),
                    ("Sentiment Score", sentiment_score, 25, "#34d399"),
                    ("Contextual Relevance", relevance_score, 10, "#f472b6"),
                ]

                for fname, fscore, fmax, fcolor in factors:
                    pct = int((fscore / fmax) * 100) if fmax > 0 else 0
                    st.markdown(f"""
                    <div class="factor-row">
                        <div class="factor-label">
                            <span class="factor-name">{fname}</span>
                            <span class="factor-score">{fscore} / {fmax}</span>
                        </div>
                        <div class="bar-bg">
                            <div class="bar-fill" style="width:{pct}%; background:{fcolor};
                                 box-shadow:0 0 8px {fcolor}60"></div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                st.markdown('</div>', unsafe_allow_html=True)

            # Row 2: Stats
            c1, c2, c3, c4 = st.columns(4)
            pos_display = (
                f"{int((entity_data['first_position'] / max(entity_data['response_length'], 1)) * 100)}%"
                if entity_data['mentioned'] else "N/A"
            )
            sent_icon = "🟢 positive" if sentiment_label == "Positive" else (
                "🔴 negative" if sentiment_label == "Negative" else "⚪ neutral"
            )
            stats = [
                ("Mentions Found", str(entity_data['total_mentions']), "total in response"),
                ("Sentiment", sentiment_label, sent_icon),
                ("Position", pos_display, "in response"),
                ("LLM Used", "Llama3", "via Groq API"),
            ]
            for col, (label, val, desc) in zip([c1, c2, c3, c4], stats):
                with col:
                    st.markdown(f"""
                    <div class="stat-box">
                        <div class="stat-value">{val}</div>
                        <div class="stat-desc">{label}</div>
                        <div style="font-size:0.7rem;color:#4b5563;margin-top:2px">{desc}</div>
                    </div>
                    """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            # Row 3: LLM Response
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown('<div class="section-title">🤖 AI Response (Llama3)</div>', unsafe_allow_html=True)
            display_text = response_text[:1500] + ("..." if len(response_text) > 1500 else "")
            highlighted = highlight_brand_in_text(display_text, brand_name)
            st.markdown(f'<div class="response-box">{highlighted}</div>', unsafe_allow_html=True)

            if entity_data["mentioned"]:
                st.markdown(f"""
                <div style="margin-top:0.6rem; font-size:0.78rem; color:#6b7280">
                    <span style="background:rgba(167,139,250,0.2);color:#c4b5fd;
                          padding:2px 8px;border-radius:4px;font-family:Space Mono">
                        {brand_name}
                    </span> highlighted in purple · Found {entity_data['total_mentions']} mention(s)
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div style="margin-top:0.6rem; font-size:0.78rem; color:#ef4444">
                    ⚠️ '{brand_name}' was not found in this AI response
                </div>
                """, unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

            # Row 4: Recommendations
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown('<div class="section-title">🎯 Actionable Recommendations</div>', unsafe_allow_html=True)
            for rec in recommendations:
                st.markdown(f"""
                <div class="rec-item">
                    <span class="rec-icon">{rec['icon']}</span>
                    <span>{rec['text']}</span>
                </div>
                """, unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

            # Footer
            st.markdown("""
            <div style="text-align:center;padding:1.5rem 0;font-size:0.72rem;color:#374151;
                 letter-spacing:2px;text-transform:uppercase;font-family:Space Mono">
                Powered by Llama3 via Groq · JIS IdeaJam 2026 · PS-22 · LLM Entity Visibility Platform
            </div>
            """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  EMPTY STATE
# ─────────────────────────────────────────────
else:
    st.markdown("""
    <div style="text-align:center; padding: 3rem 1rem;">
        <div style="font-size:3.5rem; margin-bottom:1rem">🔍</div>
        <div style="font-size:1.1rem; color:#6b7280; font-weight:400">
            Enter a brand name and a search query above, then click
            <strong style="color:#a78bfa">Run Visibility Analysis</strong>
        </div>
        <div style="font-size:0.82rem; color:#4b5563; margin-top:0.8rem;
             font-family:'Space Mono',monospace">
            Example: Brand = "Aakash Institute" · Query = "best coaching institute for NEET in India"
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    steps = [
        ("01", "Query LLM", "Sends your query to Llama3 AI via Groq and collects the response"),
        ("02", "Detect Entity", "Scans the response for your brand using exact + fuzzy matching"),
        ("03", "Score Visibility", "Calculates 0–100 score: mention, position, sentiment, relevance"),
        ("04", "Get Insights", "Generates specific recommendations to improve your AI presence"),
    ]
    for col, (num, title, desc) in zip([c1, c2, c3, c4], steps):
        with col:
            st.markdown(f"""
            <div class="glass-card" style="text-align:center;padding:1.5rem 1rem">
                <div style="font-family:Space Mono;font-size:0.7rem;color:#6366f1;
                     letter-spacing:3px;margin-bottom:0.5rem">{num}</div>
                <div style="font-weight:700;font-size:1rem;margin-bottom:0.5rem;
                     color:#e8e8f0">{title}</div>
                <div style="font-size:0.78rem;color:#6b7280;line-height:1.5">{desc}</div>
            </div>
            """, unsafe_allow_html=True)
