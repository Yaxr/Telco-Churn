import streamlit as st
import pandas as pd
import joblib
import os
from PIL import Image

# Set page config
icon_path = os.path.join('static', 'app_icon.png')
app_icon = Image.open(icon_path) if os.path.exists(icon_path) else "📡"
st.set_page_config(page_title="Nexus Retention Dashboard", page_icon=app_icon, layout="centered")

# ─── PREMIUM CUSTOM CSS ───────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600;700&display=swap');

    /* ─── Global Reset ─── */
    html, body, .stApp, [data-testid="stAppViewContainer"], * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
    }
    .stApp {
        background: #07080f !important;
    }
    [data-testid="stAppViewContainer"] {
        background: 
            radial-gradient(ellipse 80% 60% at 50% 0%, rgba(99, 102, 241, 0.06) 0%, transparent 50%),
            radial-gradient(ellipse 60% 40% at 80% 100%, rgba(139, 92, 246, 0.04) 0%, transparent 50%),
            #07080f !important;
    }

    /* ─── Hide unwanted UI ─── */
    #MainMenu {visibility: hidden !important;}
    footer {visibility: hidden !important;}
    header {
        visibility: visible !important;
        background: transparent !important;
    }
    .stDeployButton,
    button[data-testid="stHeaderDeployButton"] {
        display: none !important;
    }
    [data-testid="stToolbar"] {display: none !important;}

    /* ─── Scrollbar ─── */
    ::-webkit-scrollbar {width: 5px; height: 5px;}
    ::-webkit-scrollbar-track {background: transparent;}
    ::-webkit-scrollbar-thumb {background: rgba(99, 102, 241, 0.2); border-radius: 10px;}
    ::-webkit-scrollbar-thumb:hover {background: rgba(99, 102, 241, 0.4);}

    /* ─── Tab Styling ─── */
    .stTabs [data-baseweb="tab-list"] {
        gap: 4px;
        background: rgba(255, 255, 255, 0.03);
        border-radius: 14px;
        padding: 5px;
        border: 1px solid rgba(255, 255, 255, 0.05);
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 10px;
        padding: 10px 28px;
        font-weight: 500;
        font-size: 0.82rem;
        color: rgba(255, 255, 255, 0.4) !important;
        transition: all 0.25s ease;
        border: none !important;
    }
    .stTabs [data-baseweb="tab"]:hover {
        color: rgba(255, 255, 255, 0.7) !important;
        background: rgba(255, 255, 255, 0.03);
    }
    .stTabs [aria-selected="true"] {
        background: rgba(99, 102, 241, 0.12) !important;
        color: #fff !important;
        border: none !important;
        font-weight: 600;
    }
    .stTabs [data-baseweb="tab-highlight"],
    .stTabs [data-baseweb="tab-border"] {
        display: none !important;
    }

    /* ─── Glass Cards ─── */
    div[data-testid="stVerticalBlockBorderWrapper"] > div[style*="border"] {
        border: 1px solid rgba(255, 255, 255, 0.06) !important;
        border-radius: 16px !important;
        background: rgba(255, 255, 255, 0.02) !important;
        backdrop-filter: blur(24px) !important;
        box-shadow: 0 1px 2px rgba(0, 0, 0, 0.3) !important;
        transition: all 0.3s ease;
    }
    div[data-testid="stVerticalBlockBorderWrapper"] > div[style*="border"]:hover {
        border-color: rgba(255, 255, 255, 0.1) !important;
    }

    /* ─── Metrics ─── */
    [data-testid="stMetricValue"] {
        font-size: 2rem !important;
        font-weight: 700 !important;
        color: #fff !important;
        letter-spacing: -0.04em;
        font-family: 'JetBrains Mono', monospace !important;
    }
    [data-testid="stMetricLabel"] {
        font-size: 0.7rem !important;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        color: rgba(255, 255, 255, 0.35) !important;
        font-weight: 500 !important;
    }

    /* ─── Progress Bars ─── */
    .stProgress > div > div {
        background: rgba(255, 255, 255, 0.06) !important;
        border-radius: 100px !important;
        height: 6px !important;
    }
    .stProgress > div > div > div {
        border-radius: 100px !important;
        background: linear-gradient(90deg, #6366f1, #8b5cf6) !important;
    }

    /* ─── Buttons ─── */
    .stButton > button[kind="primary"],
    .stButton > button[data-testid="stBaseButton-primary"] {
        background: #6366f1 !important;
        border: none !important;
        border-radius: 12px !important;
        font-weight: 600 !important;
        padding: 14px 24px !important;
        box-shadow: 0 2px 12px rgba(99, 102, 241, 0.25) !important;
        transition: all 0.2s ease !important;
        font-size: 0.82rem !important;
        color: #fff !important;
    }
    .stButton > button[kind="primary"]:hover,
    .stButton > button[data-testid="stBaseButton-primary"]:hover {
        background: #5558e6 !important;
        transform: translateY(-1px) !important;
        box-shadow: 0 6px 24px rgba(99, 102, 241, 0.35) !important;
    }

    /* ─── Inputs ─── */
    .stSlider [data-baseweb="slider"] [role="slider"] {
        background: #6366f1 !important;
        border: none !important;
    }

    .stSelectbox [data-baseweb="select"] > div,
    .stNumberInput [data-baseweb="input"] {
        background: rgba(255, 255, 255, 0.04) !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        border-radius: 10px !important;
    }
    .stSelectbox [data-baseweb="select"] > div:hover,
    .stNumberInput [data-baseweb="input"]:hover {
        border-color: rgba(255, 255, 255, 0.15) !important;
    }
    .stSelectbox [data-baseweb="select"] > div:focus-within,
    .stNumberInput [data-baseweb="input"]:focus-within {
        border-color: rgba(99, 102, 241, 0.5) !important;
        box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1) !important;
    }

    .stSlider label, .stSelectbox label, .stNumberInput label {
        font-size: 0.78rem !important;
        font-weight: 500 !important;
        color: rgba(255, 255, 255, 0.5) !important;
    }

    /* ─── Alert Boxes ─── */
    [data-testid="stAlert"] { border-radius: 12px !important; }

    /* ─── Dividers ─── */
    hr {
        border: none !important;
        height: 1px !important;
        background: rgba(255, 255, 255, 0.05) !important;
        margin: 1.5rem 0 !important;
    }

    /* ─── Headers ─── */
    h1, h2, h3, h4, h5 {
        font-family: 'Inter', sans-serif !important;
        letter-spacing: -0.03em !important;
    }

    /* ─── Expander ─── */
    [data-testid="stExpander"] {
        border: 1px solid rgba(255, 255, 255, 0.06) !important;
        border-radius: 14px !important;
        background: rgba(255, 255, 255, 0.02) !important;
    }
    [data-testid="stExpander"] summary {
        font-weight: 600 !important;
        font-size: 0.88rem !important;
        color: rgba(255, 255, 255, 0.75) !important;
    }
    [data-testid="stExpander"] summary:hover {
        color: #fff !important;
    }

    /* ═════════ CUSTOM HTML COMPONENTS ═════════ */

    .nx-hero {
        display: flex;
        align-items: center;
        gap: 16px;
        padding: 8px 0;
    }
    .nx-hero-icon {
        width: 44px;
        height: 44px;
        border-radius: 12px;
        background: rgba(99, 102, 241, 0.1);
        border: 1px solid rgba(99, 102, 241, 0.15);
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
    }
    .nx-hero-icon svg { width: 22px; height: 22px; color: #818cf8; }
    .nx-hero-text h1 {
        font-size: 1.5rem;
        font-weight: 700;
        color: #fff;
        margin: 0;
        line-height: 1.2;
    }
    .nx-hero-text p {
        font-size: 0.72rem;
        color: rgba(255, 255, 255, 0.35);
        margin: 3px 0 0 0;
        letter-spacing: 0.02em;
    }

    .nx-section {
        display: flex;
        align-items: center;
        gap: 10px;
        margin-bottom: 14px;
    }
    .nx-section-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        flex-shrink: 0;
    }
    .nx-section h3 {
        font-size: 1rem;
        font-weight: 600;
        color: rgba(255, 255, 255, 0.85);
        margin: 0;
    }

    .nx-status {
        border-radius: 16px;
        padding: 24px 16px;
        text-align: center;
    }
    .nx-status-danger {
        background: rgba(239, 68, 68, 0.06);
        border: 1px solid rgba(239, 68, 68, 0.12);
    }
    .nx-status-safe {
        background: rgba(34, 197, 94, 0.06);
        border: 1px solid rgba(34, 197, 94, 0.12);
    }
    .nx-status-icon {
        width: 44px; height: 44px;
        border-radius: 50%;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        margin-bottom: 12px;
    }
    .nx-status-danger .nx-status-icon {
        background: rgba(239, 68, 68, 0.1);
        border: 1px solid rgba(239, 68, 68, 0.2);
    }
    .nx-status-safe .nx-status-icon {
        background: rgba(34, 197, 94, 0.1);
        border: 1px solid rgba(34, 197, 94, 0.2);
    }
    .nx-status-icon svg { width: 20px; height: 20px; }
    .nx-status-label {
        font-size: 0.9rem;
        font-weight: 600;
        margin-bottom: 4px;
    }
    .nx-status-danger .nx-status-label { color: #fca5a5; }
    .nx-status-safe .nx-status-label { color: #86efac; }
    .nx-status-desc {
        font-size: 0.75rem;
        color: rgba(255, 255, 255, 0.35);
        line-height: 1.5;
    }

    .nx-metric {
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 16px;
        padding: 20px 16px;
        text-align: center;
    }
    .nx-metric-label {
        font-size: 0.65rem;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        color: rgba(255, 255, 255, 0.3);
        font-weight: 500;
        margin-bottom: 8px;
    }
    .nx-metric-value {
        font-size: 1.8rem;
        font-weight: 700;
        color: #fff;
        letter-spacing: -0.04em;
        font-family: 'JetBrains Mono', monospace;
        line-height: 1;
    }
    .nx-badge {
        display: inline-block;
        margin-top: 10px;
        padding: 3px 12px;
        border-radius: 100px;
        font-size: 0.6rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.08em;
    }
    .nx-badge-danger {
        background: rgba(239, 68, 68, 0.1);
        color: #fca5a5;
        border: 1px solid rgba(239, 68, 68, 0.2);
    }
    .nx-badge-safe {
        background: rgba(34, 197, 94, 0.1);
        color: #86efac;
        border: 1px solid rgba(34, 197, 94, 0.2);
    }
    .nx-bar-track {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 100px;
        height: 5px;
        margin-top: 14px;
        overflow: hidden;
    }
    .nx-bar-fill {
        height: 100%;
        border-radius: 100px;
    }
    .nx-bar-danger { background: #ef4444; }
    .nx-bar-safe { background: #22c55e; }
    .nx-bar-indigo { background: #6366f1; }

    .nx-rec {
        display: flex;
        align-items: flex-start;
        gap: 12px;
        padding: 12px 14px;
        border-radius: 12px;
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.04);
        margin-bottom: 8px;
    }
    .nx-rec:hover {
        border-color: rgba(255, 255, 255, 0.08);
    }
    .nx-rec-icon {
        width: 34px; height: 34px;
        border-radius: 9px;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
        background: rgba(99, 102, 241, 0.08);
        border: 1px solid rgba(99, 102, 241, 0.12);
    }
    .nx-rec-icon svg { width: 16px; height: 16px; color: #818cf8; }
    .nx-rec-title {
        font-size: 0.82rem;
        font-weight: 600;
        color: rgba(255, 255, 255, 0.85);
        margin-bottom: 2px;
    }
    .nx-rec-desc {
        font-size: 0.75rem;
        color: rgba(255, 255, 255, 0.4);
        line-height: 1.5;
    }

    .nx-stat {
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 14px;
        padding: 18px 14px;
        text-align: center;
    }
    .nx-stat-value {
        font-size: 1.2rem;
        font-weight: 700;
        color: #fff;
        font-family: 'JetBrains Mono', monospace;
    }
    .nx-stat-label {
        font-size: 0.6rem;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        color: rgba(255, 255, 255, 0.3);
        font-weight: 500;
        margin-top: 4px;
    }
    .nx-stat-icon {
        width: 30px; height: 30px;
        border-radius: 8px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        margin-bottom: 8px;
        background: rgba(99, 102, 241, 0.08);
        border: 1px solid rgba(99, 102, 241, 0.1);
    }
    .nx-stat-icon svg { width: 14px; height: 14px; color: #818cf8; }

    .nx-banner {
        background: rgba(99, 102, 241, 0.04);
        border: 1px solid rgba(99, 102, 241, 0.1);
        border-radius: 14px;
        padding: 16px 18px;
        display: flex;
        align-items: center;
        gap: 12px;
    }
    .nx-banner-icon {
        width: 36px; height: 36px;
        border-radius: 9px;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
        background: rgba(99, 102, 241, 0.08);
        border: 1px solid rgba(99, 102, 241, 0.12);
    }
    .nx-banner-icon svg { width: 18px; height: 18px; color: #818cf8; }
    .nx-banner-text {
        color: rgba(255, 255, 255, 0.5);
        font-size: 0.8rem;
        line-height: 1.5;
    }
    .nx-banner-text strong {
        color: rgba(255, 255, 255, 0.8);
        font-weight: 600;
    }

    .nx-chart-title {
        font-size: 0.85rem;
        font-weight: 600;
        color: rgba(255, 255, 255, 0.8);
        margin-bottom: 2px;
    }
    .nx-chart-desc {
        font-size: 0.7rem;
        color: rgba(255, 255, 255, 0.3);
        margin-bottom: 14px;
    }

    .nx-group-label {
        font-size: 0.65rem;
        font-weight: 600;
        color: rgba(255, 255, 255, 0.25);
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-bottom: 8px;
    }

    .stImage > img {
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# ─── SVG ICONS ────────────────────────────────────────────────────────
SVG = {
    "signal": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 20h.01"/><path d="M7 20v-4"/><path d="M12 20v-8"/><path d="M17 20V8"/><path d="M22 4v16"/></svg>',
    "alert": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#ef4444" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3"/><path d="M12 9v4"/><path d="M12 17h.01"/></svg>',
    "check": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#22c55e" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><path d="m9 11 3 3L22 4"/></svg>',
    "file": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/></svg>',
    "search": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>',
    "credit": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="20" height="14" x="2" y="5" rx="2"/><line x1="2" x2="22" y1="10" y2="10"/></svg>',
    "trending": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/></svg>',
    "award": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m15.477 12.89 1.515 8.526a.5.5 0 0 1-.81.47l-3.58-2.687a1 1 0 0 0-1.197 0l-3.586 2.686a.5.5 0 0 1-.81-.469l1.514-8.526"/><circle cx="12" cy="8" r="6"/></svg>',
    "shield": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/></svg>',
    "zap": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 14a1 1 0 0 1-.78-1.63l9.9-10.2a.5.5 0 0 1 .86.46l-1.92 6.02A1 1 0 0 0 13 10h7a1 1 0 0 1 .78 1.63l-9.9 10.2a.5.5 0 0 1-.86-.46l1.92-6.02A1 1 0 0 0 11 14z"/></svg>',
    "calendar": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 2v4"/><path d="M16 2v4"/><rect width="18" height="18" x="3" y="4" rx="2"/><path d="M3 10h18"/></svg>',
    "dollar": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="12" x2="12" y1="2" y2="22"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg>',
    "globe": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/></svg>',
    "brain": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 5a3 3 0 1 0-5.997.125 4 4 0 0 0-2.526 5.77 4 4 0 0 0 .556 6.588A4 4 0 1 0 12 18Z"/><path d="M12 5a3 3 0 1 1 5.997.125 4 4 0 0 1 2.526 5.77 4 4 0 0 1-.556 6.588A4 4 0 1 1 12 18Z"/><path d="M15 13a4.5 4.5 0 0 1-3-4 4.5 4.5 0 0 1-3 4"/><path d="M17.599 6.5a3 3 0 0 0 .399-1.375"/><path d="M6.003 5.125A3 3 0 0 0 6.401 6.5"/><path d="M3.477 10.896a4 4 0 0 1 .585-.396"/><path d="M19.938 10.5a4 4 0 0 1 .585.396"/><path d="M6 18a4 4 0 0 1-1.967-.516"/><path d="M19.967 17.484A4 4 0 0 1 18 18"/></svg>',
    "activity": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 12h-2.48a2 2 0 0 0-1.93 1.46l-2.35 8.36a.25.25 0 0 1-.48 0L9.24 2.18a.25.25 0 0 0-.48 0l-2.35 8.36A2 2 0 0 1 4.49 12H2"/></svg>',
    "settings": '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.08a2 2 0 0 1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z"/><circle cx="12" cy="12" r="3"/></svg>',
}

# Load models
@st.cache_resource
def load_models():
    model_path = os.path.join('models', 'knn_model.pkl')
    scaler_path = os.path.join('models', 'scaler.pkl')
    columns_path = os.path.join('models', 'model_columns.pkl')
    if os.path.exists(model_path) and os.path.exists(scaler_path) and os.path.exists(columns_path):
        return joblib.load(model_path), joblib.load(scaler_path), joblib.load(columns_path)
    return None, None, None

knn_model, scaler, model_columns = load_models()

# ─── HEADER ───────────────────────────────────────────────────────────
st.markdown(f"""
<div class="nx-hero">
    <div class="nx-hero-icon">{SVG["signal"]}</div>
    <div class="nx-hero-text">
        <h1>Nexus Retention</h1>
        <p>Powered by Optimized KNN Analytics</p>
    </div>
</div>
""", unsafe_allow_html=True)

st.divider()

if knn_model is None:
    st.error("Model files not found! Please run `python train_model.py` first.")
    st.stop()

# ─── TABS ─────────────────────────────────────────────────────────────
tab_predict, tab_metrics = st.tabs(["Risk Analysis", "Model Intelligence"])

# ─── TAB 1: PREDICTION ───────────────────────────────────────────────
with tab_predict:

    # ─── Input Form (in main area, always visible) ────────────────────
    with st.expander("⚙️  Customer Parameters — Click to configure", expanded=True):
        st.markdown('<p class="nx-group-label">Financial Profile</p>', unsafe_allow_html=True)
        fc1, fc2, fc3 = st.columns(3)
        with fc1:
            tenure = st.slider("Tenure (Months)", 0, 72, 12)
        with fc2:
            monthly_charges = st.number_input("Monthly Charges ($)", min_value=18.0, max_value=120.0, value=50.0)
        with fc3:
            total_charges = st.number_input("Total Charges ($)", min_value=0.0, max_value=10000.0, value=50.0 * tenure if tenure > 0 else 0.0)

        st.markdown('<p class="nx-group-label">Service Details</p>', unsafe_allow_html=True)
        sc1, sc2 = st.columns(2)
        with sc1:
            contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
            internet_service = st.selectbox("Internet Service", ["Fiber optic", "DSL", "No"])
        with sc2:
            payment_method = st.selectbox("Payment Method", ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"])
            paperless_billing = st.selectbox("Paperless Billing", ["Yes", "No"])

    analyze_btn = st.button("Run Diagnostics", type="primary", use_container_width=True)

    st.markdown("")

    # ─── Main results area ────────────────────────────────────────────
    if analyze_btn:
        with st.spinner("Processing..."):
            input_df = pd.DataFrame(columns=model_columns)
            input_df.loc[0] = 0
            input_df['tenure'] = float(tenure)
            input_df['MonthlyCharges'] = float(monthly_charges)
            input_df['TotalCharges'] = float(total_charges)
            input_df['Contract_Two year'] = 1.0 if contract == "Two year" else 0.0
            input_df['InternetService_Fiber optic'] = 1.0 if internet_service == "Fiber optic" else 0.0
            input_df['PaymentMethod_Electronic check'] = 1.0 if payment_method == "Electronic check" else 0.0
            input_df['PaperlessBilling_Yes'] = 1.0 if paperless_billing == "Yes" else 0.0

            input_scaled = scaler.transform(input_df)
            prediction = knn_model.predict(input_scaled)[0]
            churn_prob = knn_model.predict_proba(input_scaled)[0][1]
            retention_prob = 1 - churn_prob

        # Results header
        st.markdown(f"""
        <div class="nx-section">
            <div class="nx-section-dot" style="background: #6366f1;"></div>
            <h3>Diagnostic Results</h3>
        </div>
        """, unsafe_allow_html=True)

        res_col1, res_col2, res_col3 = st.columns([1, 1, 1], gap="small")

        with res_col1:
            if prediction == 1:
                st.markdown(f"""
                <div class="nx-status nx-status-danger">
                    <div class="nx-status-icon">{SVG["alert"]}</div>
                    <div class="nx-status-label">High Churn Risk</div>
                    <div class="nx-status-desc">Behavior aligns with historical churn patterns.</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="nx-status nx-status-safe">
                    <div class="nx-status-icon">{SVG["check"]}</div>
                    <div class="nx-status-label">Stable Customer</div>
                    <div class="nx-status-desc">Exhibiting high loyalty markers.</div>
                </div>
                """, unsafe_allow_html=True)

        with res_col2:
            badge_cls = "nx-badge-danger" if churn_prob > 0.5 else "nx-badge-safe"
            badge_txt = "Critical" if churn_prob > 0.5 else "Safe"
            bar_cls = "nx-bar-danger" if churn_prob > 0.5 else "nx-bar-indigo"
            st.markdown(f"""
            <div class="nx-metric">
                <div class="nx-metric-label">Churn Probability</div>
                <div class="nx-metric-value">{churn_prob*100:.1f}%</div>
                <span class="nx-badge {badge_cls}">{badge_txt}</span>
                <div class="nx-bar-track"><div class="nx-bar-fill {bar_cls}" style="width: {churn_prob*100:.0f}%"></div></div>
            </div>
            """, unsafe_allow_html=True)

        with res_col3:
            ret_badge = "nx-badge-safe" if retention_prob > 0.5 else "nx-badge-danger"
            ret_txt = "Strong" if retention_prob > 0.5 else "Weak"
            ret_bar = "nx-bar-safe" if retention_prob > 0.5 else "nx-bar-indigo"
            st.markdown(f"""
            <div class="nx-metric">
                <div class="nx-metric-label">Retention Probability</div>
                <div class="nx-metric-value">{retention_prob*100:.1f}%</div>
                <span class="nx-badge {ret_badge}">{ret_txt}</span>
                <div class="nx-bar-track"><div class="nx-bar-fill {ret_bar}" style="width: {retention_prob*100:.0f}%"></div></div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Actionable Intelligence
        st.markdown(f"""
        <div class="nx-section">
            <div class="nx-section-dot" style="background: #f59e0b;"></div>
            <h3>Actionable Intelligence</h3>
        </div>
        """, unsafe_allow_html=True)

        with st.container(border=True):
            if prediction == 1:
                st.warning("**Retention Protocol Recommended**")
                recs = []
                if contract == "Month-to-month":
                    recs.append((SVG["file"], "Offer Contract Incentive", "Transition to a 1-year contract using a promotional discount. Month-to-month contracts have the highest historical churn rate."))
                if internet_service == "Fiber optic":
                    recs.append((SVG["search"], "Service Quality Audit", "Fiber optic customers are highly price-sensitive. Review monthly charges vs. service quality perception."))
                if payment_method == "Electronic check":
                    recs.append((SVG["credit"], "Auto-Pay Enrollment", "Encourage switching to automatic credit card payments to reduce billing friction and involuntary churn."))
                if not recs:
                    recs.append((SVG["shield"], "General Retention", "Monitor customer engagement and proactively reach out with personalized retention offers."))
                for svg, title, desc in recs:
                    st.markdown(f'<div class="nx-rec"><div class="nx-rec-icon">{svg}</div><div><div class="nx-rec-title">{title}</div><div class="nx-rec-desc">{desc}</div></div></div>', unsafe_allow_html=True)
            else:
                st.info("**Growth Protocol Recommended**")
                recs = [(SVG["trending"], "Upsell Opportunity", "Customer is stable. Target with premium service add-ons to increase ARPU.")]
                if tenure > 24:
                    recs.append((SVG["award"], "Loyalty Reward", "Acknowledge their 2+ years of loyalty with a small perk to solidify brand advocacy."))
                for svg, title, desc in recs:
                    st.markdown(f'<div class="nx-rec"><div class="nx-rec-icon">{svg}</div><div><div class="nx-rec-title">{title}</div><div class="nx-rec-desc">{desc}</div></div></div>', unsafe_allow_html=True)
    else:
        # Awaiting input
        st.markdown(f"""
        <div class="nx-banner">
            <div class="nx-banner-icon">{SVG["zap"]}</div>
            <span class="nx-banner-text">Adjust the parameters above and click <strong>Run Diagnostics</strong> to analyze churn risk.</span>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown(f"""
        <div class="nx-section">
            <div class="nx-section-dot" style="background: #6366f1;"></div>
            <h3>Current Parameters</h3>
        </div>
        """, unsafe_allow_html=True)

        c1, c2, c3, c4 = st.columns(4, gap="small")
        with c1:
            st.markdown(f'<div class="nx-stat"><div class="nx-stat-icon">{SVG["calendar"]}</div><div class="nx-stat-value">{tenure} mos</div><div class="nx-stat-label">Tenure</div></div>', unsafe_allow_html=True)
        with c2:
            st.markdown(f'<div class="nx-stat"><div class="nx-stat-icon">{SVG["dollar"]}</div><div class="nx-stat-value">${monthly_charges:.0f}</div><div class="nx-stat-label">Monthly Cost</div></div>', unsafe_allow_html=True)
        with c3:
            st.markdown(f'<div class="nx-stat"><div class="nx-stat-icon">{SVG["file"]}</div><div class="nx-stat-value">{contract.split("-")[0]}</div><div class="nx-stat-label">Contract</div></div>', unsafe_allow_html=True)
        with c4:
            st.markdown(f'<div class="nx-stat"><div class="nx-stat-icon">{SVG["globe"]}</div><div class="nx-stat-value">{internet_service.split(" ")[0]}</div><div class="nx-stat-label">Internet</div></div>', unsafe_allow_html=True)

# ─── TAB 2: METRICS ──────────────────────────────────────────────────
with tab_metrics:
    st.markdown(f"""
    <div class="nx-section">
        <div class="nx-section-dot" style="background: #8b5cf6;"></div>
        <h3>Algorithmic Feature Selection</h3>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="nx-banner" style="margin-bottom: 20px;">
        <div class="nx-banner-icon">{SVG["brain"]}</div>
        <span class="nx-banner-text">
            To combat the <em>Curse of Dimensionality</em>, we reduced 
            the feature space from <strong>30 dimensions</strong> to the <strong>7 most significant</strong> drivers.
        </span>
    </div>
    """, unsafe_allow_html=True)

    m_col1, m_col2 = st.columns(2, gap="small")
    with m_col1:
        with st.container(border=True):
            st.markdown('<p class="nx-chart-title">Mutual Information Scores</p>', unsafe_allow_html=True)
            st.markdown('<p class="nx-chart-desc">Correlation strength with the target variable.</p>', unsafe_allow_html=True)
            if os.path.exists('static/feature_importance.png'):
                st.image('static/feature_importance.png', use_container_width=True)

    with m_col2:
        with st.container(border=True):
            st.markdown('<p class="nx-chart-title">Elbow-Point Optimization</p>', unsafe_allow_html=True)
            st.markdown('<p class="nx-chart-desc">Optimal balance of complexity vs performance.</p>', unsafe_allow_html=True)
            if os.path.exists('static/feature_optimization.png'):
                st.image('static/feature_optimization.png', use_container_width=True)

    st.divider()

    st.markdown(f"""
    <div class="nx-section">
        <div class="nx-section-dot" style="background: #22c55e;"></div>
        <h3>Model Evaluation — Test Set</h3>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="nx-banner" style="margin-bottom: 20px;">
        <div class="nx-banner-icon">{SVG["activity"]}</div>
        <span class="nx-banner-text">
            Performance of the optimized <strong>7-feature model</strong> on unseen test data.
        </span>
    </div>
    """, unsafe_allow_html=True)

    e_col1, e_col2 = st.columns(2, gap="small")
    with e_col1:
        with st.container(border=True):
            st.markdown('<p class="nx-chart-title">Confusion Matrix</p>', unsafe_allow_html=True)
            st.markdown('<p class="nx-chart-desc">Predicted vs actual classification breakdown.</p>', unsafe_allow_html=True)
            if os.path.exists('static/confusion_matrix.png'):
                st.image('static/confusion_matrix.png', use_container_width=True)

    with e_col2:
        with st.container(border=True):
            st.markdown('<p class="nx-chart-title">ROC Curve</p>', unsafe_allow_html=True)
            st.markdown('<p class="nx-chart-desc">True positive vs false positive rate tradeoff.</p>', unsafe_allow_html=True)
            if os.path.exists('static/roc_curve.png'):
                st.image('static/roc_curve.png', use_container_width=True)
