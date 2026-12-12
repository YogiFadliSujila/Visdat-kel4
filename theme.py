"""Editorial Light theme untuk layout remote Superstore.

Struktur & konten mengikuti repo burgermahardika/Superstore-Giant-Dashboard-Visdat.
Lapisan ini hanya mengatur palet, tipografi, permukaan, dan animasi.
"""

import streamlit as st

THEME_PALETTE = {
    "bg_main": "#F7F5F0",
    "bg_card": "#FFFFFF",
    "bg_elevated": "#FCFAF5",
    "bg_soft": "#F1EDE4",
    "border": "#E2DCCF",
    "border_strong": "#CFC6B5",
    "text_primary": "#141414",
    "text_secondary": "#3F3B36",
    "text_muted": "#6B655C",
    "text_soft": "#7A7368",
    "orange_ink": "#C2410C",
    "accent_gold": "#E4572E",
    "accent_emerald": "#0F766E",
    "accent_blue": "#3F6C8E",
    "accent_coral": "#B42318",
    "discrete_colors": ["#E4572E", "#0F766E", "#B7791F", "#3F6C8E", "#7E4E65"],
    "sequential_scale": ["#F7F2E8", "#EFE2CA", "#E4CFA9", "#D9B483", "#B87A4C"],
    "heat_scale": ["#F7F2E8", "#EFE2CA", "#E4CFA9", "#D9B483", "#C99665", "#B87A4C"],
    "treemap_scale": ["#F4EDE0", "#E8D6B5", "#D9B483", "#C99665", "#B87A4C"],
}

FONT_BODY = "'Inter', 'Segoe UI', sans-serif"
FONT_HEADING = "'Newsreader', Georgia, serif"

PLOTLY_CONFIG = {
    "displayModeBar": "hover",
    "displaylogo": False,
    "modeBarButtonsToRemove": ["lasso2d", "select2d", "autoScale2d", "zoomIn2d", "zoomOut2d"],
}

SVG_ICONS = {
    "clock": """<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><polyline points="12 7 12 12 15.5 14"/></svg>""",
    "box": """<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/><polyline points="3.27 6.96 12 12.01 20.73 6.96"/><line x1="12" y1="22.08" x2="12" y2="12"/></svg>""",
    "wallet": """<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="5" width="20" height="14" rx="2"/><line x1="2" y1="10" x2="22" y2="10"/></svg>""",
    "trend": """<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/></svg>""",
    "logo": """<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2L2 7l10 5 10-5-10-5z"/><path d="M2 17l10 5 10-5"/><path d="M2 12l10 5 10-5"/></svg>""",
}


def _root_vars() -> str:
    lines = ["  color-scheme: light;"]
    for key, value in THEME_PALETTE.items():
        if isinstance(value, str):
            lines.append(f"  --{key.replace('_', '-')}: {value};")
    lines.append(f"  --font-body: {FONT_BODY};")
    lines.append(f"  --font-heading: {FONT_HEADING};")
    lines.append("  --ease: cubic-bezier(0.22, 1, 0.36, 1);")
    return ":root {\n" + "\n".join(lines) + "\n}"


_CSS = _root_vars() + """
* { box-sizing: border-box; }

html, body, [class*="css"] {
    font-family: var(--font-body) !important;
    color: var(--text-primary) !important;
}

[data-testid="stAppViewContainer"] *:focus-visible {
    outline: 2px solid rgba(228, 87, 46, 0.55) !important;
    outline-offset: 2px !important;
}

/* Kertas hangat + tekstur titik tipis, tanpa glow/glass. */
.stApp {
    background-color: var(--bg-main) !important;
    background-image:
        radial-gradient(ellipse 70% 45% at 8% -4%, rgba(228, 87, 46, 0.045) 0%, transparent 62%),
        radial-gradient(ellipse 60% 42% at 94% 4%, rgba(15, 118, 110, 0.040) 0%, transparent 60%),
        radial-gradient(rgba(20, 20, 20, 0.032) 1px, transparent 1px) !important;
    background-size: 100% 100%, 100% 100%, 26px 26px !important;
    background-attachment: fixed !important;
    color: var(--text-primary) !important;
}

[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: transparent !important;
}

[data-testid="stHeader"],
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stSidebar"],
[data-testid="collapsedControl"],
[data-testid="stSidebarCollapsedControl"],
footer {
    display: none !important;
    visibility: hidden !important;
    height: 0 !important;
}

.block-container {
    padding: 1.6rem 2.3rem 3.2rem 2.3rem !important;
    max-width: 1460px !important;
}

::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: var(--bg-main); }
::-webkit-scrollbar-thumb {
    background: #D8D0C2;
    border: 2px solid var(--bg-main);
    border-radius: 999px;
}
::-webkit-scrollbar-thumb:hover { background: #C4BAA8; }
::selection { background: rgba(228, 87, 46, 0.18); color: var(--text-primary); }

/* ---------------------------------------------------------------- header */
.app-shell-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 14px;
    padding-bottom: 1.15rem;
    margin-bottom: 1.15rem;
    border-bottom: 1px solid var(--border);
}
.brand-wrap {
    display: flex;
    align-items: center;
    gap: 13px;
}
.brand-mark {
    width: 42px;
    height: 42px;
    border-radius: 8px;
    background: var(--accent-gold);
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 8px 18px -12px rgba(228, 87, 46, 0.8);
    flex-shrink: 0;
}
.app-title {
    font-family: var(--font-heading);
    font-size: 2.15rem !important;
    font-weight: 600;
    letter-spacing: -0.015em;
    color: var(--text-primary);
    margin: 0;
    line-height: 1.2;
}
.app-sub {
    font-size: 0.8rem;
    color: var(--text-muted);
    margin-top: 3px;
}
.header-meta {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
}
.meta-chip {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 999px;
    padding: 7px 14px;
    font-size: 0.75rem;
    font-weight: 500;
    color: var(--text-muted);
}
.live-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background-color: var(--accent-emerald);
    box-shadow: 0 0 0 4px rgba(15, 118, 110, 0.10);
    display: inline-block;
}

/* -------------------------------------------------------------- surfaces */
[class*="st-key-card_"] {
    background: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    padding: 18px 22px !important;
    box-sizing: border-box !important;
    box-shadow: 0 18px 40px -36px rgba(20, 20, 20, 0.26) !important;
    transition: border-color 0.3s var(--ease), box-shadow 0.3s var(--ease) !important;
}
[class*="st-key-card_"]:hover {
    border-color: #D9A995 !important;
    box-shadow: 0 24px 48px -38px rgba(20, 20, 20, 0.32) !important;
}

/* ---------------------------------------------------------------- filter */
[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] label {
    color: var(--text-muted) !important;
    font-size: 0.66rem !important;
    font-weight: 700 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.08em !important;
    margin-bottom: 5px !important;
}

.stMultiSelect div[data-rac] {
    background-color: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    min-height: 40px !important;
    box-shadow: none !important;
    transition: border-color 0.18s ease, box-shadow 0.18s ease !important;
}
.stMultiSelect div[data-rac]:hover,
.stMultiSelect div[data-rac]:focus-within {
    border-color: #D9A995 !important;
    box-shadow: 0 0 0 3px rgba(228, 87, 46, 0.07) !important;
}
.stMultiSelect input {
    color: var(--text-primary) !important;
    font-size: 0.82rem !important;
}
.stMultiSelect input::placeholder { color: var(--text-soft) !important; }

[data-tag] {
    background-color: #FDF1EB !important;
    border: 1px solid #F3CDBD !important;
    border-radius: 4px !important;
    color: var(--orange-ink) !important;
    font-size: 0.75rem !important;
}
[data-tag] span,
[data-tag] button { color: var(--orange-ink) !important; }
[data-tag] button:hover {
    background-color: #F9E3D8 !important;
    border-radius: 3px;
}

[data-baseweb="select"] > div {
    background-color: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--text-primary) !important;
    min-height: 40px !important;
    box-shadow: none !important;
}
[data-baseweb="select"] input,
[data-baseweb="select"] span { color: var(--text-primary) !important; }
[data-baseweb="select"] input::placeholder { color: var(--text-soft) !important; }

[data-baseweb="popover"],
[data-baseweb="popover"] > div,
ul[role="listbox"] {
    background-color: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    padding: 4px !important;
    box-shadow: 0 18px 38px -26px rgba(20, 20, 20, 0.35) !important;
}

[data-testid="stMultiSelectDropdown"] {
    background-color: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    box-shadow: 0 18px 38px -26px rgba(20, 20, 20, 0.35) !important;
    overflow: hidden;
}
[role="option"] {
    background-color: transparent !important;
    color: var(--text-primary) !important;
    font-size: 0.82rem !important;
    border-radius: 5px !important;
}
[role="option"]:hover,
[role="option"][data-focused],
[role="option"][aria-selected="true"] {
    background-color: #FDF1EB !important;
    color: var(--orange-ink) !important;
}

li[role="option"] {
    background-color: transparent !important;
    color: var(--text-primary) !important;
    font-size: 0.82rem !important;
    border-radius: 5px !important;
    margin: 2px 0 !important;
}
li[role="option"]:hover,
li[role="option"][aria-selected="true"] {
    background-color: #FDF1EB !important;
    color: var(--orange-ink) !important;
}

.stButton > button {
    background-color: var(--bg-card) !important;
    color: var(--text-muted) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    height: 40px !important;
    font-size: 0.8rem !important;
    font-weight: 600 !important;
    box-shadow: none !important;
    transition: all 0.18s ease !important;
}
.stButton > button:hover {
    border-color: #D9A995 !important;
    color: var(--orange-ink) !important;
    background-color: #FDF1EB !important;
    transform: translateY(-1px);
}

/* ------------------------------------------------------------------- kpi */
.kpi-reveal { height: 100%; }
.kpi-card {
    position: relative;
    height: 100%;
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 20px 22px;
    box-shadow: 0 18px 38px -34px rgba(20, 20, 20, 0.28);
    transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
}
.kpi-card::before {
    content: "";
    position: absolute;
    top: -1px;
    left: 22px;
    width: 38px;
    height: 2px;
    background: var(--accent-gold);
}
.kpi-card:hover {
    transform: translateY(-2px);
    border-color: #D9A995;
    box-shadow: 0 24px 44px -34px rgba(20, 20, 20, 0.32);
}
.kpi-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 12px;
}
.kpi-label {
    font-size: 0.68rem;
    font-weight: 700;
    color: var(--text-muted);
    text-transform: uppercase;
    letter-spacing: 0.07em;
}
.kpi-icon {
    width: 36px;
    height: 36px;
    border-radius: 7px;
    display: flex;
    align-items: center;
    justify-content: center;
}
.kpi-value {
    font-size: 1.82rem;
    font-weight: 600;
    color: var(--text-primary);
    letter-spacing: -0.03em;
    font-variant-numeric: tabular-nums;
    line-height: 1.15;
    font-family: var(--font-body);
}
.kpi-footer {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    margin-top: 11px;
    font-size: 0.74rem;
    color: var(--text-soft);
}
.badge-gold {
    background-color: #FDF1EB;
    color: var(--orange-ink);
    padding: 3px 10px;
    border-radius: 999px;
    font-weight: 600;
    font-size: 0.7rem;
}
.badge-pos {
    background-color: #E7F2EE;
    color: var(--accent-emerald);
    padding: 3px 10px;
    border-radius: 999px;
    font-weight: 600;
    font-size: 0.7rem;
}
.badge-blue {
    background-color: #ECF1F6;
    color: var(--accent-blue);
    padding: 3px 10px;
    border-radius: 999px;
    font-weight: 600;
    font-size: 0.7rem;
}
.badge-neg {
    background-color: #FBEAE8;
    color: var(--accent-coral);
    padding: 3px 10px;
    border-radius: 999px;
    font-weight: 600;
    font-size: 0.7rem;
}
.kpi-bar-track {
    width: 100%;
    height: 4.5px;
    background-color: var(--bg-soft);
    border-radius: 999px;
    margin-top: 13px;
    overflow: hidden;
}
.kpi-bar-fill {
    height: 100%;
    border-radius: 999px;
}

/* ------------------------------------------------------------- card text */
.card-head {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 12px;
    flex-wrap: wrap;
    margin-bottom: 8px;
}
.card-title {
    font-family: var(--font-heading);
    font-size: 1.16rem;
    font-weight: 600;
    color: var(--text-primary);
    letter-spacing: -0.01em;
    margin: 0;
    line-height: 1.3;
}
.card-sub {
    font-size: 0.75rem;
    color: var(--text-muted);
    margin-top: 2px;
}
.card-pill {
    font-size: 0.7rem;
    font-weight: 600;
    color: var(--orange-ink);
    background-color: #FDF1EB;
    border: 1px solid #F3CDBD;
    padding: 4px 12px;
    border-radius: 999px;
    white-space: nowrap;
}
.card-note {
    font-size: 0.77rem;
    line-height: 1.58;
    color: var(--text-muted);
    border-top: 1px solid var(--border);
    padding-top: 11px;
    margin-top: 4px;
}
.card-note strong {
    color: var(--text-secondary);
    font-weight: 600;
}

/* ------------------------------------------------------------------ tabs */
[data-testid="stTabs"] [data-baseweb="tab-list"],
.stTabs [data-baseweb="tab-list"] {
    gap: 24px !important;
    background: transparent !important;
    border: none !important;
    border-bottom: 1px solid var(--border) !important;
    border-radius: 0 !important;
    padding: 0 !important;
    margin-bottom: 18px !important;
    box-shadow: none !important;
}

[data-testid="stTabs"] [data-testid="stTab"][role="tab"] {
    background: transparent !important;
    border: none !important;
    border-bottom: 2px solid transparent !important;
    border-radius: 0 !important;
    color: var(--text-muted) !important;
    padding: 8px 2px 11px !important;
    margin-bottom: -1px !important;
    font-size: 0.84rem !important;
    font-weight: 600 !important;
    cursor: pointer;
}
[data-testid="stTabs"] [data-testid="stTab"][role="tab"] p {
    color: inherit !important;
    font-size: inherit !important;
    font-weight: inherit !important;
}
[data-testid="stTabs"] [data-testid="stTab"][role="tab"]:hover {
    color: var(--text-primary) !important;
}
[data-testid="stTabs"] [data-testid="stTab"][role="tab"][aria-selected="true"] {
    color: var(--orange-ink) !important;
    border-bottom: 2px solid var(--accent-gold) !important;
}

[data-testid="stTabs"] button[data-baseweb="tab"],
[data-testid="stTabs"] button[role="tab"],
.stTabs button[data-baseweb="tab"],
.stTabs button[role="tab"] {
    background: none !important;
    background-color: transparent !important;
    box-shadow: none !important;
    outline: none !important;
    border: none !important;
    border-bottom: 2px solid transparent !important;
    border-radius: 0 !important;
    padding: 8px 2px 11px 2px !important;
    margin-bottom: -1px !important;
    color: var(--text-muted) !important;
    font-size: 0.84rem !important;
    font-weight: 600 !important;
    transition: color 0.18s ease, border-color 0.18s ease !important;
}
button[data-baseweb="tab"] *,
button[role="tab"] * {
    background: transparent !important;
    color: inherit !important;
}
button[data-baseweb="tab"]:hover,
button[role="tab"]:hover { color: var(--text-primary) !important; }
[data-testid="stTabs"] button[data-baseweb="tab"][aria-selected="true"],
[data-testid="stTabs"] button[role="tab"][aria-selected="true"],
button[data-baseweb="tab"][aria-selected="true"] {
    border-bottom: 2px solid var(--accent-gold) !important;
    color: var(--orange-ink) !important;
}
button[data-baseweb="tab"]::before,
button[data-baseweb="tab"]::after,
button[role="tab"]::before,
button[role="tab"]::after,
[data-baseweb="tab-highlight"],
[data-baseweb="tab-border"] {
    display: none !important;
    height: 0 !important;
    opacity: 0 !important;
}
[data-baseweb="tab-panel"] {
    background: transparent !important;
    outline: none !important;
    box-shadow: none !important;
}

/* -------------------------------------------------------------- dataframe */
[data-testid="stDataFrame"] > div {
    border-radius: 8px !important;
    overflow: hidden !important;
    border: 1px solid var(--border) !important;
}

/* Root treemap Plotly tetap #444 saat colorscale dipakai; samakan dengan kartu. */
.st-key-card_tree .js-plotly-plot .treemaplayer path[style*="rgb(68, 68, 68)"] {
    fill: var(--bg-card) !important;
}

/* --------------------------------------------------------------- animation */
@keyframes header-in {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes card-slide {
    from { transform: translateY(14px); }
    to { transform: translateY(0); }
}

.app-shell-header { animation: header-in 0.55s var(--ease) both; }
.kpi-reveal { animation: header-in 0.55s var(--ease) 0.08s both; }
.st-key-card_filter { animation: header-in 0.55s var(--ease) 0.14s both; }

@supports (animation-timeline: view()) {
    @media (prefers-reduced-motion: no-preference) {
        [class*="st-key-card_"]:not(.st-key-card_filter) {
            animation: card-slide linear both;
            animation-timeline: view();
            animation-range: entry 8% cover 30%;
        }
    }
}

/* --------------------------------------------------------------- responsive */
@media (max-width: 1120px) {
    [data-testid="stMain"] [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {
        min-width: calc(50% - 16px);
    }
    .card-title { font-size: 1.08rem; }
}

@media (max-width: 760px) {
    .block-container {
        padding: 1.1rem 0.9rem 2.4rem 0.9rem !important;
    }
    .app-title { font-size: 1.6rem !important; }
    .app-sub { font-size: 0.74rem; }
    .meta-chip { font-size: 0.69rem; padding: 6px 11px; }
    [data-testid="stMain"] [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {
        min-width: 100%;
    }
    [class*="st-key-card_"] { padding: 14px 14px !important; }
    .kpi-card { padding: 17px 16px; }
    .kpi-value { font-size: 1.65rem; }
    .kpi-footer { flex-wrap: wrap; }
}

@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation-duration: 0.001ms !important;
        animation-delay: 0ms !important;
        transition-duration: 0.001ms !important;
    }
}
"""


def card_container(key: str):
    """Container kartu tanpa border kaku bawaan Streamlit."""
    try:
        return st.container(border=False, key=f"card_{key}")
    except TypeError:
        return st.container(border=True)


def apply_custom_theme() -> None:
    st.markdown(f"<style>{_CSS}</style>", unsafe_allow_html=True)


def render_kpi_card(
    label: str,
    value: str,
    badge_text: str,
    sub_text: str,
    icon_key: str,
    accent_color: str = "#E4572E",
    badge_type: str = "gold",
    progress_pct: float | None = None,
) -> None:
    badge_cls = {
        "gold": "badge-gold",
        "pos": "badge-pos",
        "blue": "badge-blue",
        "neg": "badge-neg",
    }.get(badge_type, "badge-gold")

    bar_html = ""
    if progress_pct is not None:
        clamped = max(5.0, min(100.0, progress_pct))
        bar_html = (
            f'<div class="kpi-bar-track">'
            f'<div class="kpi-bar-fill" style="width:{clamped:.1f}%; background:linear-gradient(90deg, {accent_color}, {accent_color}BB);"></div>'
            f"</div>"
        )

    st.markdown(
        f"""
        <div class="kpi-reveal">
            <div class="kpi-card">
                <div class="kpi-top">
                    <div class="kpi-label">{label}</div>
                    <div class="kpi-icon" style="color:{accent_color}; background-color:{accent_color}1F; border:1px solid {accent_color}33;">
                        {SVG_ICONS[icon_key]}
                    </div>
                </div>
                <div class="kpi-value">{value}</div>
                <div class="kpi-footer">
                    <span class="{badge_cls}">{badge_text}</span>
                    <span>{sub_text}</span>
                </div>
                {bar_html}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_card_header(title: str, subtitle: str, pill: str = "") -> None:
    pill_html = f'<div class="card-pill">{pill}</div>' if pill else ""
    st.markdown(
        f"""
        <div class="card-head">
            <div>
                <div class="card-title">{title}</div>
                <div class="card-sub">{subtitle}</div>
            </div>
            {pill_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_card_note(text: str) -> None:
    st.markdown(f'<div class="card-note"><strong>Catatan:</strong> {text}</div>', unsafe_allow_html=True)


def style_plotly_fig(
    fig,
    xaxis_title: str = "",
    yaxis_title: str = "",
    height: int = 330,
    is_geo: bool = False,
    show_legend: bool = True,
):
    fig.update_layout(
        title=None,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=THEME_PALETTE["text_secondary"], family=FONT_BODY, size=11.5),
        showlegend=show_legend,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0,
            bgcolor="rgba(0,0,0,0)",
            title_text="",
            font=dict(size=11, color=THEME_PALETTE["text_muted"]),
        ),
        hoverlabel=dict(
            bgcolor=THEME_PALETTE["bg_card"],
            bordercolor=THEME_PALETTE["border_strong"],
            font=dict(color=THEME_PALETTE["text_primary"], size=12, family=FONT_BODY),
        ),
        margin=dict(l=6, r=10, t=34 if show_legend else 12, b=8),
        height=height,
    )

    if is_geo:
        fig.update_layout(margin=dict(l=0, r=0, t=4, b=0))
        fig.update_geos(
            bgcolor="rgba(0,0,0,0)",
            landcolor="#EDE6D9",
            lakecolor=THEME_PALETTE["bg_main"],
            subunitcolor="#D8D0C2",
            countrycolor="#D8D0C2",
            coastlinecolor="#D8D0C2",
            showlakes=True,
            showframe=False,
        )
    else:
        fig.update_xaxes(
            title_text=xaxis_title,
            title_font=dict(size=11, color=THEME_PALETTE["text_muted"]),
            tickfont=dict(size=11, color=THEME_PALETTE["text_soft"]),
            gridcolor=THEME_PALETTE["border"],
            showline=True,
            linecolor="#D8D0C2",
            zeroline=False,
            automargin=True,
        )
        fig.update_yaxes(
            title_text=yaxis_title,
            title_font=dict(size=11, color=THEME_PALETTE["text_muted"]),
            tickfont=dict(size=11, color=THEME_PALETTE["text_soft"]),
            gridcolor=THEME_PALETTE["border"],
            showline=False,
            zerolinecolor=THEME_PALETTE["border"],
            automargin=True,
        )

    return fig
