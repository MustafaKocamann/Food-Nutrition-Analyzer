"""
Food Nutrition Analyzer · Premium Streamlit UI
Dark health-tech theme · Gemini AI · RAG-powered
"""

from __future__ import annotations

import streamlit as st

from src.core.config import settings
from src.core.exceptions import FoodNutritionAnalyzerError
from src.core.logging import setup_logging
from src.llm.gemini_client import GeminiClient
from src.rag.retriever import NutritionRetriever
from src.services.nutrition_service import NutritionService

# ─────────────────────────── Page Config ──────────────────────────────────────
st.set_page_config(
    page_title="Food Nutrition Analyzer",
    page_icon="🥗",
    layout="wide",
    initial_sidebar_state="expanded",
)

setup_logging(settings.logging.level)

# ─────────────────────────── CSS ──────────────────────────────────────────────
def inject_custom_css() -> None:
    st.markdown("""
    <style>
    /* ══ Fonts ══ */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700;800&display=swap');

    /* ══ Global Reset ══ */
    html, body, [class*="css"], .stApp {
        font-family: 'Inter', -apple-system, sans-serif !important;
        background-color: #070B12 !important;
        color: #E2E8F0 !important;
    }
    #MainMenu, footer, header { visibility: hidden; }
    .block-container {
        padding: 1.5rem 2.5rem 4rem !important;
        max-width: 1080px !important;
    }

    /* ══ Global Markdown readability (dark bg everywhere) ══ */
    .stMarkdown p, .stMarkdown span { color: #CBD5E1 !important; }
    .stMarkdown li               { color: #CBD5E1 !important; margin-bottom:0.35rem; }
    .stMarkdown h1, .stMarkdown h2 {
        font-family: 'Space Grotesk', sans-serif !important;
        color: #F1F5F9 !important;
        font-weight: 700 !important;
        border-bottom: 1px solid rgba(255,255,255,0.06) !important;
        padding-bottom: 0.4rem !important;
        margin-top: 1.6rem !important;
    }
    .stMarkdown h3 { color: #4ADE80 !important; font-family:'Space Grotesk',sans-serif !important; font-weight:600 !important; margin-top:1.1rem !important; }
    .stMarkdown h4 { color: #38BDF8 !important; font-weight:600 !important; margin-top:0.9rem !important; }
    .stMarkdown strong, .stMarkdown b { color: #F1F5F9 !important; font-weight:600 !important; }
    .stMarkdown em  { color: #94A3B8 !important; }
    .stMarkdown a   { color: #38BDF8 !important; }
    .stMarkdown code {
        background: rgba(255,255,255,0.06) !important;
        color: #86EFAC !important;
        padding: 2px 7px !important;
        border-radius: 5px !important;
    }
    .stMarkdown blockquote {
        border-left: 3px solid #22C55E !important;
        background: rgba(34,197,94,0.05) !important;
        padding: 0.6rem 1rem !important;
        border-radius: 0 8px 8px 0 !important;
        color: #94A3B8 !important;
    }
    .stMarkdown table { width:100% !important; border-collapse:collapse !important; font-size:0.9rem !important; }
    .stMarkdown thead th {
        background: rgba(34,197,94,0.1) !important;
        color: #4ADE80 !important;
        font-weight:600 !important;
        padding: 0.55rem 1rem !important;
        border: 1px solid rgba(34,197,94,0.15) !important;
    }
    .stMarkdown tbody td {
        padding: 0.5rem 1rem !important;
        border: 1px solid rgba(255,255,255,0.05) !important;
        color: #CBD5E1 !important;
    }
    .stMarkdown tbody tr:nth-child(even) td { background: rgba(255,255,255,0.02) !important; }
    .stMarkdown hr { border:none !important; border-top:1px solid rgba(255,255,255,0.06) !important; margin:1.25rem 0 !important; }

    /* ══ Sidebar ══ */
    section[data-testid="stSidebar"] {
        background: #0B1222 !important;
        border-right: 1px solid rgba(255,255,255,0.05) !important;
    }
    section[data-testid="stSidebar"] .stMarkdown p,
    section[data-testid="stSidebar"] .stMarkdown li,
    section[data-testid="stSidebar"] .stMarkdown span {
        color: #94A3B8 !important;
    }
    section[data-testid="stSidebar"] .stMarkdown h3 {
        color: #E2E8F0 !important;
    }

    /* ══ Hero ══ */
    .hero {
        background: linear-gradient(135deg,
            rgba(34,197,94,0.07) 0%,
            rgba(11,17,32,0.95) 45%,
            rgba(20,184,166,0.05) 100%);
        border: 1px solid rgba(34,197,94,0.14);
        border-radius: 24px;
        padding: 3rem 3.5rem 2.75rem;
        margin-bottom: 1.75rem;
        position: relative;
        overflow: hidden;
    }
    .hero::before {
        content:'';
        position:absolute; top:-80px; right:-80px;
        width:320px; height:320px;
        background: radial-gradient(circle, rgba(34,197,94,0.09) 0%, transparent 65%);
        border-radius:50%; pointer-events:none;
    }
    .hero::after {
        content:'';
        position:absolute; bottom:-50px; left:60px;
        width:200px; height:200px;
        background: radial-gradient(circle, rgba(251,113,133,0.06) 0%, transparent 65%);
        border-radius:50%; pointer-events:none;
    }
    .hero-badge {
        display: inline-flex;
        align-items: center;
        gap: 7px;
        background: rgba(34,197,94,0.1);
        border: 1px solid rgba(34,197,94,0.28);
        color: #4ADE80;
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.1em;
        text-transform: uppercase;
        padding: 5px 16px;
        border-radius: 100px;
        margin-bottom: 1.4rem;
    }
    .hero-title {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 2.9rem;
        font-weight: 800;
        color: #F8FAFC;
        margin: 0 0 0.75rem;
        letter-spacing: -0.03em;
        line-height: 1.1;
    }
    .hero-title .accent { color: #22C55E; }
    .hero-sub {
        font-size: 1.05rem;
        color: #94A3B8;
        line-height: 1.75;
        max-width: 560px;
        margin: 0 0 2rem;
    }
    .hero-caps {
        display: flex;
        gap: 1rem;
        flex-wrap: wrap;
        border-top: 1px solid rgba(255,255,255,0.05);
        padding-top: 1.75rem;
    }
    .hero-cap {
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.07);
        border-radius: 12px;
        padding: 0.6rem 1.1rem;
        font-size: 0.8rem;
        color: #94A3B8;
        display: flex;
        align-items: center;
        gap: 7px;
    }
    .hero-cap-dot {
        width:7px; height:7px;
        background:#22C55E;
        border-radius:50%;
        flex-shrink:0;
    }

    /* ══ Query Card ══ */
    .qcard {
        background: rgba(15,23,42,0.85);
        border: 1px solid rgba(148,163,184,0.11);
        border-radius: 20px;
        padding: 2rem 2.25rem;
        margin-bottom: 1.5rem;
        backdrop-filter: blur(12px);
    }
    .qcard-title {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1rem;
        font-weight: 600;
        color: #F1F5F9;
        margin-bottom: 1.25rem;
    }
    .tag-row {
        display: flex;
        flex-wrap: wrap;
        gap: 7px;
        margin-bottom: 1.1rem;
    }
    .tag {
        background: rgba(34,197,94,0.07);
        border: 1px solid rgba(34,197,94,0.2);
        color: #86EFAC;
        font-size: 0.75rem;
        font-weight: 500;
        padding: 4px 12px;
        border-radius: 100px;
    }

    /* ══ Streamlit Input ══ */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        background: #0F172A !important;
        border: 1.5px solid rgba(148,163,184,0.15) !important;
        border-radius: 12px !important;
        color: #F1F5F9 !important;
        font-size: 0.97rem !important;
        font-family: 'Inter', sans-serif !important;
    }
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: rgba(34,197,94,0.45) !important;
        box-shadow: 0 0 0 3px rgba(34,197,94,0.08) !important;
    }
    .stTextInput > div > div > input::placeholder,
    .stTextArea > div > div > textarea::placeholder { color: #475569 !important; }
    .stTextInput label, .stTextArea label {
        color: #94A3B8 !important;
        font-size: 0.83rem !important;
        font-weight: 500 !important;
    }

    /* ══ Primary CTA Button ══ */
    div[data-testid="stButton"] > button[kind="primary"] {
        background: linear-gradient(135deg, #16A34A 0%, #22C55E 100%) !important;
        border: none !important;
        border-radius: 12px !important;
        color: #ffffff !important;
        font-weight: 700 !important;
        font-size: 0.95rem !important;
        letter-spacing: 0.02em !important;
        padding: 0.7rem 2.4rem !important;
        box-shadow: 0 4px 18px rgba(34,197,94,0.28) !important;
        transition: box-shadow .2s, transform .15s !important;
        width: 100% !important;
    }
    div[data-testid="stButton"] > button[kind="primary"]:hover {
        box-shadow: 0 6px 26px rgba(34,197,94,0.42) !important;
        transform: translateY(-1px) !important;
    }

    /* ══ Secondary Preset Buttons ══ */
    div[data-testid="stButton"] > button[kind="secondary"] {
        background: rgba(15,23,42,0.7) !important;
        border: 1px solid rgba(148,163,184,0.12) !important;
        border-radius: 10px !important;
        color: #94A3B8 !important;
        font-size: 0.77rem !important;
        font-weight: 500 !important;
        padding: 0.45rem 0.7rem !important;
        line-height: 1.45 !important;
        min-height: 50px !important;
        transition: all .2s !important;
    }
    div[data-testid="stButton"] > button[kind="secondary"]:hover {
        background: rgba(34,197,94,0.08) !important;
        border-color: rgba(34,197,94,0.28) !important;
        color: #4ADE80 !important;
    }

    /* ══ Empty State ══ */
    .empty-state {
        background: rgba(15,23,42,0.6);
        border: 1px dashed rgba(148,163,184,0.12);
        border-radius: 20px;
        padding: 4rem 2rem;
        text-align: center;
        margin-top: 0.5rem;
    }
    .empty-icon  { font-size: 3.5rem; line-height:1; margin-bottom:1rem; }
    .empty-title {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.3rem;
        font-weight: 600;
        color: #E2E8F0;
        margin-bottom: 0.5rem;
    }
    .empty-sub { font-size:0.88rem; color:#64748B; line-height:1.65; max-width:420px; margin:0 auto; }

    /* ══ Result Card — DARK + HIGH CONTRAST ══ */
    .rcard {
        background: #0D1526;
        border: 1px solid rgba(34,197,94,0.18);
        border-radius: 20px;
        overflow: hidden;
        margin-top: 1.5rem;
    }
    .rcard-header {
        background: linear-gradient(90deg, rgba(34,197,94,0.12) 0%, transparent 80%);
        border-bottom: 1px solid rgba(34,197,94,0.12);
        padding: 1.1rem 1.75rem;
        display: flex;
        align-items: center;
        gap: 0.7rem;
    }
    .rcard-dot { width:8px; height:8px; background:#22C55E; border-radius:50%;
                 box-shadow:0 0 8px rgba(34,197,94,0.7); flex-shrink:0; }
    .rcard-htitle {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 0.92rem; font-weight:600; color:#E2E8F0;
    }
    .rcard-badge {
        margin-left:auto;
        background:rgba(34,197,94,0.1);
        border:1px solid rgba(34,197,94,0.25);
        color:#4ADE80;
        font-size:0.68rem; font-weight:700;
        letter-spacing:0.07em; text-transform:uppercase;
        padding:3px 11px; border-radius:100px;
    }
    /* The markdown body — explicit dark bg + light text */
    .rcard-body {
        padding: 1.75rem 2rem;
        background: #0D1526 !important;
        color: #CBD5E1 !important;
        font-size: 0.97rem;
        line-height: 1.85;
    }
    .rcard-body * { color: inherit !important; }
    .rcard-body h1, .rcard-body h2 {
        font-family: 'Space Grotesk', sans-serif !important;
        color: #F1F5F9 !important;
        font-weight: 700 !important;
        letter-spacing: -0.02em;
        margin-top: 1.8rem !important;
        margin-bottom: 0.6rem !important;
        padding-bottom: 0.45rem;
        border-bottom: 1px solid rgba(255,255,255,0.06) !important;
    }
    .rcard-body h3 {
        font-family: 'Space Grotesk', sans-serif !important;
        color: #4ADE80 !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        margin-top: 1.3rem !important;
        margin-bottom: 0.35rem !important;
    }
    .rcard-body h4 {
        color: #38BDF8 !important;
        font-size: 0.92rem !important;
        font-weight: 600 !important;
        margin-top: 1rem !important;
    }
    .rcard-body strong, .rcard-body b { color: #F1F5F9 !important; font-weight: 600 !important; }
    .rcard-body em, .rcard-body i { color: #94A3B8 !important; }
    .rcard-body ul, .rcard-body ol { padding-left: 1.5rem !important; }
    .rcard-body li { margin-bottom: 0.4rem !important; color: #CBD5E1 !important; }
    .rcard-body a { color: #38BDF8 !important; }
    .rcard-body code {
        background: rgba(255,255,255,0.06) !important;
        color: #86EFAC !important;
        padding: 2px 7px !important;
        border-radius: 5px !important;
        font-size: 0.9em !important;
    }
    .rcard-body blockquote {
        border-left: 3px solid #22C55E !important;
        background: rgba(34,197,94,0.05) !important;
        padding: 0.7rem 1.1rem !important;
        border-radius: 0 10px 10px 0 !important;
        margin: 0.8rem 0 !important;
        color: #94A3B8 !important;
    }
    .rcard-body table {
        width: 100% !important;
        border-collapse: collapse !important;
        font-size: 0.9rem !important;
        margin: 1rem 0 !important;
    }
    .rcard-body th {
        background: rgba(34,197,94,0.1) !important;
        color: #4ADE80 !important;
        font-weight: 600 !important;
        padding: 0.6rem 1rem !important;
        border: 1px solid rgba(34,197,94,0.15) !important;
    }
    .rcard-body td {
        padding: 0.5rem 1rem !important;
        border: 1px solid rgba(255,255,255,0.05) !important;
        color: #CBD5E1 !important;
    }
    .rcard-body tr:nth-child(even) td {
        background: rgba(255,255,255,0.02) !important;
    }
    .rcard-body hr {
        border: none !important;
        border-top: 1px solid rgba(255,255,255,0.07) !important;
        margin: 1.5rem 0 !important;
    }
    /* Streamlit renders markdown INSIDE .stMarkdown — also lock those */
    .rcard-body .stMarkdown p { color: #CBD5E1 !important; }

    /* ══ Error Card ══ */
    .err-card {
        background: rgba(239,68,68,0.06);
        border: 1px solid rgba(239,68,68,0.22);
        border-radius: 16px;
        padding: 1.5rem 1.75rem;
        margin-top: 1.5rem;
    }
    .err-title { color: #FCA5A5; font-family:'Space Grotesk',sans-serif;
                 font-size:1rem; font-weight:600; margin-bottom:0.4rem; }
    .err-body  { color: #F87171; font-size:0.87rem; opacity:.85; }

    /* ══ Warn Banner ══ */
    .warn-banner {
        background: rgba(245,158,11,0.07);
        border: 1px solid rgba(245,158,11,0.22);
        border-radius: 12px;
        padding: 0.85rem 1.2rem;
        font-size: 0.87rem;
        color: #FDE68A;
        margin-top: 0.75rem;
    }

    /* ══ Config Error ══ */
    .cfg-card {
        background: rgba(251,113,133,0.06);
        border: 1px solid rgba(251,113,133,0.22);
        border-radius: 16px;
        padding: 1.75rem 2rem;
        margin-top: 1rem;
    }
    .cfg-title { color:#FDA4AF; font-family:'Space Grotesk',sans-serif;
                 font-size:1.05rem; font-weight:700; margin-bottom:0.5rem; }
    .cfg-body  { color:#FCA5A5; font-size:0.88rem; line-height:1.65; }
    .cfg-body code { background:rgba(255,255,255,0.08); padding:2px 7px;
                     border-radius:5px; color:#86EFAC; }

    /* ══ Divider ══ */
    .vdiv { height:1px; background:rgba(255,255,255,0.05); margin:1.25rem 0; }

    /* ══ Footer ══ */
    .footnote {
        text-align:center; font-size:0.75rem; color:#1E293B;
        padding: 2.5rem 1rem 0.5rem; line-height:1.6;
    }
    .footnote strong { color:#334155; }
    </style>
    """, unsafe_allow_html=True)


# ─────────────────────────── Service ──────────────────────────────────────────
@st.cache_resource
def get_nutrition_service() -> NutritionService:
    """Cached service factory. Raises FoodNutritionAnalyzerError on bad config."""
    settings.validate_secrets()
    llm = GeminiClient(
        api_key=settings.google_api_key,
        model=settings.llm.model,
        temperature=settings.llm.temperature,
        max_output_tokens=settings.llm.max_output_tokens,
        fallback_models=settings.llm.fallback_models,
        retry_attempts=settings.llm.retry_attempts,
        retry_delay_seconds=settings.llm.retry_delay_seconds,
    )
    retriever = NutritionRetriever(
        data_path=settings.nutrition_data_path,
        top_k=settings.rag.top_k,
        use_llama_index=settings.rag.enabled,
    )
    return NutritionService(llm_client=llm, retriever=retriever)


# ─────────────────────────── Sidebar ──────────────────────────────────────────
def render_sidebar() -> None:
    with st.sidebar:
        st.markdown("""
        <div style="padding:0.25rem 0 1.25rem;">
            <div style="font-family:'Space Grotesk',sans-serif;font-size:1.2rem;
                        font-weight:700;color:#F1F5F9;letter-spacing:-0.02em;">
                🥗 NutritionAI
            </div>
            <div style="font-size:0.78rem;color:#475569;margin-top:2px;">
                Powered by Gemini · RAG
            </div>
        </div>
        <div class="vdiv"></div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div style="font-size:0.68rem;font-weight:700;letter-spacing:0.1em;
                    text-transform:uppercase;color:#475569;margin-bottom:0.7rem;">
            Nasıl Çalışır?
        </div>""", unsafe_allow_html=True)

        steps = [
            ("🖊", "Besin adı veya soru yazın"),
            ("📚", "Yerel veri tabanında anlamsal arama yapılır"),
            ("🤖", "Gemini AI yapılandırılmış analiz üretir"),
            ("📋", "Sonuç beslenme raporu olarak sunulur"),
        ]
        for icon, text in steps:
            st.markdown(f"""
            <div style="display:flex;gap:0.65rem;align-items:flex-start;
                        margin-bottom:0.7rem;">
                <div style="background:rgba(34,197,94,0.1);border-radius:8px;
                            padding:4px 7px;font-size:0.85rem;flex-shrink:0;">
                    {icon}
                </div>
                <div style="font-size:0.82rem;color:#64748B;line-height:1.5;
                            padding-top:2px;">
                    {text}
                </div>
            </div>""", unsafe_allow_html=True)

        st.markdown('<div class="vdiv"></div>', unsafe_allow_html=True)

        st.markdown("""
        <div style="font-size:0.68rem;font-weight:700;letter-spacing:0.1em;
                    text-transform:uppercase;color:#475569;margin-bottom:0.7rem;">
            Örnek Sorular
        </div>""", unsafe_allow_html=True)

        examples = [
            "Hangi meyveler potasyum açısından zengindir?",
            "Protein açısından en iyi besinler nelerdir?",
            "Avokado sağlıklı mı?",
            "Lif açısından zengin besinler hangileri?",
            "Kalp sağlığı için iyi besinler nelerdir?",
        ]
        for ex in examples:
            st.markdown(f"""
            <div style="background:rgba(34,197,94,0.05);border:1px solid
                        rgba(34,197,94,0.14);border-radius:9px;padding:7px 12px;
                        font-size:0.79rem;color:#86EFAC;margin-bottom:6px;
                        line-height:1.4;">
                {ex}
            </div>""", unsafe_allow_html=True)

        st.markdown('<div class="vdiv"></div>', unsafe_allow_html=True)

        st.markdown(f"""
        <div style="font-size:0.68rem;font-weight:700;letter-spacing:0.1em;
                    text-transform:uppercase;color:#475569;margin-bottom:0.5rem;">
            Sistem
        </div>
        <div style="font-size:0.8rem;color:#4ADE80;margin-bottom:4px;">
            ⚡ {settings.llm.model}
        </div>
        <div style="font-size:0.8rem;color:#38BDF8;margin-bottom:4px;">
            📚 RAG {"Aktif" if settings.rag.enabled else "Devre Dışı"}
        </div>
        <div style="font-size:0.8rem;color:#A78BFA;">
            🌡 Temperature: {settings.llm.temperature}
        </div>
        <div class="vdiv"></div>
        <div style="font-size:0.68rem;color:#1E293B;text-align:center;
                    line-height:1.55;margin-top:0.25rem;">
            Bu uygulama yalnızca eğitim amaçlıdır.<br>
            Tıbbi tavsiye değildir.
        </div>""", unsafe_allow_html=True)


# ─────────────────────────── Hero ─────────────────────────────────────────────
def render_hero() -> None:
    caps = [
        ("⚡", "Gemini AI"),
        ("📚", "Semantic Search"),
        ("💚", "Health Score"),
        ("🔗", "Smart Pairings"),
        ("🌿", "Turkish Output"),
    ]
    caps_html = "".join(
        f'<div class="hero-cap"><div class="hero-cap-dot"></div>{icon} {label}</div>'
        for icon, label in caps
    )
    st.markdown(f"""
    <div class="hero">
        <div class="hero-badge">✦ AI-Powered Nutrition Intelligence</div>
        <h1 class="hero-title">Food <span class="accent">Nutrition</span> Analyzer</h1>
        <p class="hero-sub">
            Besinleri analiz et, makroları keşfet, akıllı gıda önerileri al.<br>
            Yapay zeka ve yerel veri tabanı ile güçlendirilmiş beslenme asistanı.
        </p>
        <div class="hero-caps">{caps_html}</div>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────── Query Panel ──────────────────────────────────────
_PRESETS = [
    "🍌  Muz ve avokadoyu karşılaştır",
    "🥝  Potasyumca zengin meyveler",
    "💪  Protein açısından zengin besinler",
    "❤️  Kalp dostu besinler",
    "🌾  Lif açısından zengin besinler",
]


def render_query_panel() -> tuple[str, bool]:
    """Returns (query_text, clicked)."""
    # ── Section title (plain markdown — no wrapping div)
    st.markdown(
        '<p style="font-family:\'Space Grotesk\',sans-serif;font-size:1.05rem;'
        'font-weight:600;color:#F1F5F9;margin:0 0 1.1rem;">'
        '🔍 Besin adı veya beslenme sorusunu girin</p>',
        unsafe_allow_html=True,
    )

    # ── Preset buttons
    st.markdown(
        '<p style="font-size:0.68rem;font-weight:700;letter-spacing:0.1em;'
        'text-transform:uppercase;color:#475569;margin:0 0 0.45rem;">Hızlı Öneriler</p>',
        unsafe_allow_html=True,
    )
    cols = st.columns(len(_PRESETS))
    for i, label in enumerate(_PRESETS):
        if cols[i].button(label, key=f"preset_{i}", use_container_width=True):
            # Write into the SAME key the text_input uses so it fills on rerun
            clean = label.split("  ", 1)[-1] if "  " in label else label
            st.session_state["query_input"] = clean

    # ── Text input (key="query_input" — session_state is set above by presets)
    user_query: str = st.text_input(
        "Sorunuzu yazın:",
        placeholder="Örn: Hangi meyveler potasyum açısından zengindir?",
        key="query_input",
        label_visibility="collapsed",
    )

    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
    clicked = st.button("🥗  Analiz Et", type="primary", use_container_width=True)
    return user_query.strip(), clicked


# ─────────────────────────── Empty State ──────────────────────────────────────
def render_empty_state() -> None:
    st.markdown("""
    <div class="empty-state">
        <div class="empty-icon">🔬</div>
        <div class="empty-title">Analize Başlayın</div>
        <div class="empty-sub">
            Herhangi bir yiyecek adı veya beslenme sorusu yazın.<br>
            Yapay zeka sizi detaylı bir beslenme raporu ile karşılayacak.
        </div>
        <div class="tag-row" style="justify-content:center;margin-top:1.5rem;">
            <span class="tag">Makro Besinler</span>
            <span class="tag">Vitamin & Mineral</span>
            <span class="tag">Sağlık Skoru</span>
            <span class="tag">Akıllı Eşleşme</span>
            <span class="tag">Türkçe Analiz</span>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────── Result Card ──────────────────────────────────────
def render_result_card(query: str, markdown_body: str) -> None:
    """Result header as self-contained HTML, body via native st.markdown.

    Streamlit cannot nest widgets inside open HTML tags across separate
    st.markdown() calls. We render the card header as a complete, closed
    HTML block, then emit the markdown body directly — the global .stMarkdown
    CSS rules handle dark-theme styling.
    """
    # ── Header — fully self-contained, no open tags ──
    st.markdown(f"""
    <div class="rcard-header" style="
        background: linear-gradient(90deg, rgba(34,197,94,0.12) 0%, transparent 80%);
        border: 1px solid rgba(34,197,94,0.18);
        border-radius: 16px 16px 0 0;
        padding: 1.1rem 1.75rem;
        display: flex;
        align-items: center;
        gap: 0.7rem;
        margin-top: 1.5rem;
    ">
        <div class="rcard-dot"></div>
        <div class="rcard-htitle">
            📋 Nutrition Intelligence Report
            <span style="font-weight:400;color:#475569;font-size:0.85em;">
                &mdash; "{query}"
            </span>
        </div>
        <div class="rcard-badge">✓ Tamamlandı</div>
    </div>
    """, unsafe_allow_html=True)

    # ── Body — native Streamlit markdown (styled by global .stMarkdown CSS) ──
    with st.container():
        st.markdown(
            "<div style='background:#0D1526;border:1px solid rgba(34,197,94,0.1);"
            "border-top:none;border-radius:0 0 16px 16px;"
            "padding:1.6rem 2rem 1.6rem;'></div>",
            unsafe_allow_html=True,
        )
        st.markdown(markdown_body)


# ─────────────────────────── Error Card ───────────────────────────────────────
def render_error_card(message: str, detail: str | None = None) -> None:
    st.markdown(f"""
    <div class="err-card">
        <div class="err-title">⚠️ Bir hata oluştu</div>
        <div class="err-body">{message}</div>
    </div>
    """, unsafe_allow_html=True)
    if detail:
        with st.expander("Teknik detay", expanded=False):
            st.code(detail, language="text")


# ─────────────────────────── Config Error ─────────────────────────────────────
def render_config_error() -> None:
    st.markdown("""
    <div class="cfg-card">
        <div class="cfg-title">🔐 API Yapılandırma Hatası</div>
        <div class="cfg-body">
            Proje kök dizinindeki <code>.env</code> dosyasında geçerli bir
            <code>GOOGLE_API_KEY</code> bulunamadı.<br><br>
            Lütfen aşağıdaki gibi tanımlayın:
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.code("GOOGLE_API_KEY=your_gemini_api_key_here", language="bash")
    st.stop()


# ─────────────────────────── Footer ───────────────────────────────────────────
def render_footer() -> None:
    st.markdown("""
    <div class="footnote">
        Bu araç yalnızca <strong>eğitim ve bilgilendirme</strong> amaçlıdır.
        İçerikler tıbbi tavsiye niteliği taşımaz.<br>
        Sağlık kararları için lütfen uzman bir diyetisyen veya hekime başvurun.<br>
        <span style="opacity:0.35;">Food Nutrition Analyzer · Gemini AI · RAG</span>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────── Main ─────────────────────────────────────────────
def main() -> None:
    inject_custom_css()
    render_sidebar()
    render_hero()

    # Load service (halt on config failure)
    service: NutritionService | None = None
    try:
        service = get_nutrition_service()
    except FoodNutritionAnalyzerError:
        render_config_error()

    # Input
    user_query, clicked = render_query_panel()

    # ── Decide what to show ──────────────────────────────────────────────
    if clicked:
        if not user_query:
            st.markdown("""
            <div class="warn-banner">
                ⚠️ Lütfen analiz etmek istediğiniz bir besin adı veya soru girin.
            </div>""", unsafe_allow_html=True)
        else:
            with st.spinner("🔬  Besin verileri taranıyor ve analiz hazırlanıyor..."):
                try:
                    result = service.analyze(user_query)  # type: ignore[union-attr]
                    st.session_state["last_result"] = result
                    st.session_state["last_query"]  = user_query
                except Exception as exc:
                    render_error_card(
                        "Analiz oluşturulurken bir sorun oluştu.",
                        detail=str(exc),
                    )

    # ── Persistent result or empty state ────────────────────────────────
    if "last_result" in st.session_state:
        render_result_card(
            st.session_state["last_query"],
            st.session_state["last_result"],
        )
    elif not clicked:
        render_empty_state()

    render_footer()


if __name__ == "__main__":
    main()
