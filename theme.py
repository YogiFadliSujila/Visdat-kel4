"""Design system: palet, CSS global, dan styling Plotly.

Nilai warna di sini harus sinkron dengan .streamlit/config.toml (tema native).
CSS hanya menangani komposisi, komponen kustom, dan animasi.
"""

import streamlit as st

THEME_PALETTE = {
    "bg_main": "#070C16",
    "bg_card": "#0E1626",
    "bg_card_alt": "#0B1424",
    "bg_soft": "#121D30",
    "border": "#1C2A3E",
    "border_strong": "#2A425E",
    "text_primary": "#E8EDF6",
    "text_muted": "#93A4BF",
    "text_faint": "#6B7F9B",
    "amber": "#F5B942",
    "cyan": "#4CC9F0",
    "emerald": "#34D399",
    "rose": "#FB7185",
    "violet": "#A78BFA",
    "grid": "rgba(147, 164, 191, 0.10)",
    "discrete_colors": ["#F5B942", "#4CC9F0", "#A78BFA", "#34D399", "#FB7185"],
    "sequential_scale": ["#16324A", "#4CC9F0", "#F5B942", "#FB7185"],
    "treemap_scale": ["#0F2536", "#155E75", "#0E7490", "#B45309", "#7C2D12"],
    "heat_scale": ["#0B1F2F", "#155E75", "#0E7490", "#B45309", "#9A3412"],
    "discount_scale": ["#4CC9F0", "#F5B942", "#FB7185"],
}

FONT_BODY = "'Plus Jakarta Sans', 'Segoe UI', sans-serif"
FONT_HEADING = "'Space Grotesk', 'Segoe UI', sans-serif"

PLOTLY_CONFIG = {"displayModeBar": False, "responsive": True}


def _root_vars() -> str:
    lines = []
    for key, value in THEME_PALETTE.items():
        if isinstance(value, str):
            lines.append(f"  --{key.replace('_', '-')}: {value};")
    lines.append(f"  --font-body: {FONT_BODY};")
    lines.append(f"  --font-heading: {FONT_HEADING};")
    lines.append("  --ease: cubic-bezier(0.22, 1, 0.36, 1);")
    return ":root {\n" + "\n".join(lines) + "\n}"


_CSS = _root_vars() + """
* { box-sizing: border-box; }

html, body, .stApp, [data-testid="stAppViewContainer"] {
    font-family: var(--font-body);
}

.stApp {
    background:
        radial-gradient(1100px 560px at 12% -8%, rgba(76, 201, 240, 0.10), transparent 62%),
        radial-gradient(900px 520px at 88% -4%, rgba(245, 185, 66, 0.07), transparent 60%),
        var(--bg-main);
    color: var(--text-primary);
}

[data-testid="stAppViewContainer"] { background: transparent; }
[data-testid="stHeader"] { background: transparent; }
footer { visibility: hidden; }
.stDeployButton { display: none; }
[data-testid="stToolbar"], #MainMenu { display: none !important; }

.block-container,
[data-testid="stMainBlockContainer"] {
    max-width: 1240px;
    padding: 3.2rem 2rem 2.6rem;
}

::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: #070C16; }
::-webkit-scrollbar-thumb {
    background: #1F3147;
    border: 2px solid #070C16;
    border-radius: 999px;
}
::-webkit-scrollbar-thumb:hover { background: #2A425E; }
::selection { background: rgba(245, 185, 66, 0.28); color: #fff; }

/* ---------------------------------------------------------------- sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, var(--bg-card) 0%, #08111F 100%);
    border-right: 1px solid var(--border);
}
[data-testid="stSidebar"] .block-container {
    max-width: none;
    padding: 1.4rem 1rem 2rem;
}
[data-testid="stSidebar"] label[data-testid="stWidgetLabel"] p {
    font-size: 0.78rem;
    font-weight: 500;
    color: var(--text-muted);
}
[data-testid="stSidebar"] .stMultiSelect div[data-rac] {
    background-color: var(--bg-card-alt);
    border: 1px solid var(--border);
    border-radius: 10px;
    transition: border-color 0.2s ease, box-shadow 0.2s ease;
}
[data-testid="stSidebar"] .stMultiSelect div[data-rac]:hover,
[data-testid="stSidebar"] .stMultiSelect div[data-rac]:focus-within {
    border-color: var(--border-strong);
    box-shadow: 0 0 0 3px rgba(245, 185, 66, 0.06);
}
[data-testid="stSidebar"] [data-tag] {
    background-color: rgba(245, 185, 66, 0.10) !important;
    border: 1px solid rgba(245, 185, 66, 0.26) !important;
    border-radius: 7px !important;
    color: #F3C766 !important;
}
[data-testid="stSidebar"] [data-tag] span,
[data-testid="stSidebar"] [data-tag] button { color: #F3C766 !important; }
[data-testid="stSidebar"] [data-tag] button:hover {
    background-color: rgba(245, 185, 66, 0.18) !important;
    border-radius: 4px;
}
[data-testid="stSidebar"] .stMultiSelect input::placeholder { color: var(--text-faint); }
[data-testid="stTooltipIcon"] svg { color: var(--text-faint); }

.side-head {
    display: flex;
    align-items: center;
    gap: 11px;
    margin-bottom: 2px;
}
.side-mark {
    display: grid;
    place-items: center;
    width: 32px;
    height: 32px;
    border-radius: 9px;
    font-family: var(--font-heading);
    font-size: 0.95rem;
    font-weight: 600;
    color: var(--bg-main);
    background: linear-gradient(135deg, var(--amber), #F7CE72);
    box-shadow: 0 8px 22px -12px rgba(245, 185, 66, 0.9);
}
.side-title {
    font-family: var(--font-heading);
    font-size: 1.02rem;
    font-weight: 600;
    letter-spacing: -0.01em;
    color: var(--text-primary);
}
.side-sub { margin-top: 1px; font-size: 0.7rem; color: var(--text-faint); }

.filter-label {
    margin: 18px 0 5px;
    font-size: 0.62rem;
    font-weight: 700;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: var(--text-faint);
}
.filter-label:first-of-type { margin-top: 8px; }

.side-meta {
    margin-top: 18px;
    padding: 13px 14px;
    border: 1px solid var(--border);
    border-radius: 14px;
    background: rgba(11, 20, 36, 0.72);
}
.side-meta-title {
    margin-bottom: 8px;
    font-size: 0.62rem;
    font-weight: 700;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: var(--text-faint);
}
.side-meta-row {
    display: flex;
    justify-content: space-between;
    gap: 10px;
    padding: 4px 0;
    font-size: 0.75rem;
    color: var(--text-muted);
}
.side-meta-row b { color: var(--text-primary); font-weight: 600; }

/* ------------------------------------------------------------------- hero */
.hero {
    position: relative;
    overflow: hidden;
    isolation: isolate;
    padding: 36px 38px 30px;
    margin-bottom: 6px;
    border: 1px solid var(--border);
    border-radius: 26px;
    background:
        linear-gradient(135deg, rgba(18, 29, 48, 0.94) 0%, rgba(8, 15, 28, 0.98) 58%, rgba(10, 18, 33, 0.98) 100%);
    box-shadow:
        inset 0 1px 0 rgba(255, 255, 255, 0.035),
        0 40px 90px -60px rgba(0, 0, 0, 0.9);
}
.hero::before {
    content: "";
    position: absolute;
    inset: 0;
    z-index: -1;
    background-image:
        linear-gradient(rgba(147, 164, 191, 0.065) 1px, transparent 1px),
        linear-gradient(90deg, rgba(147, 164, 191, 0.065) 1px, transparent 1px);
    background-size: 46px 46px;
    -webkit-mask-image: radial-gradient(120% 110% at 18% 0%, #000 18%, transparent 72%);
    mask-image: radial-gradient(120% 110% at 18% 0%, #000 18%, transparent 72%);
    pointer-events: none;
}
.hero::after {
    content: "";
    position: absolute;
    top: -180px;
    right: -120px;
    z-index: -1;
    width: 480px;
    height: 480px;
    background: radial-gradient(circle, rgba(76, 201, 240, 0.16), transparent 66%);
    pointer-events: none;
}
.hero-eyebrow {
    display: inline-flex;
    align-items: center;
    gap: 9px;
    padding: 7px 12px;
    border: 1px solid rgba(245, 185, 66, 0.24);
    border-radius: 999px;
    background: rgba(245, 185, 66, 0.07);
    color: #F3C766;
    font-size: 0.66rem;
    font-weight: 600;
    letter-spacing: 0.18em;
    text-transform: uppercase;
}
.hero-eyebrow::before {
    content: "";
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: var(--amber);
    box-shadow: 0 0 10px rgba(245, 185, 66, 0.85);
}
.hero h1 {
    max-width: 880px;
    margin: 16px 0 12px;
    font-family: var(--font-heading);
    font-size: clamp(2rem, 4vw, 3.2rem);
    font-weight: 600;
    line-height: 1.05;
    letter-spacing: -0.035em;
    color: var(--text-primary);
}
.hero-sub {
    max-width: 720px;
    margin: 0;
    font-size: 0.97rem;
    line-height: 1.65;
    color: var(--text-muted);
}
.hero-sub b { color: var(--text-primary); font-weight: 600; }
.hero-meta {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-top: 20px;
}
.chip {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    padding: 6px 11px;
    border: 1px solid var(--border);
    border-radius: 999px;
    background: rgba(7, 12, 22, 0.45);
    font-size: 0.73rem;
    color: var(--text-muted);
    white-space: nowrap;
}
.chip b {
    color: var(--text-primary);
    font-weight: 600;
    font-variant-numeric: tabular-nums;
}
.chip-dot {
    width: 5px;
    height: 5px;
    border-radius: 50%;
    background: var(--cyan);
}

/* -------------------------------------------------------------------- kpi */
.kpi-reveal { height: 100%; }
.kpi-card {
    position: relative;
    height: 100%;
    min-height: 138px;
    padding: 16px 16px 14px;
    border: 1px solid var(--border);
    border-radius: 16px;
    background: linear-gradient(180deg, rgba(18, 29, 48, 0.92) 0%, rgba(11, 20, 36, 0.94) 100%);
    overflow: hidden;
    transition:
        transform 0.35s var(--ease),
        border-color 0.35s var(--ease),
        box-shadow 0.35s var(--ease);
}
.kpi-card::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    width: 56px;
    height: 2px;
    background: linear-gradient(90deg, var(--amber), transparent);
}
.kpi-card:hover {
    transform: translateY(-3px);
    border-color: rgba(245, 185, 66, 0.38);
    box-shadow: 0 22px 46px -30px rgba(0, 0, 0, 0.95);
}
.kpi-top {
    display: block;
    padding-right: 38px;
}
.kpi-label {
    display: block;
    font-size: 0.63rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--text-muted);
    white-space: nowrap;
}
.kpi-icon {
    position: absolute;
    top: 14px;
    right: 14px;
    display: grid;
    place-items: center;
    width: 30px;
    height: 30px;
    flex: 0 0 auto;
    border: 1px solid rgba(76, 201, 240, 0.20);
    border-radius: 9px;
    background: rgba(76, 201, 240, 0.08);
    color: var(--cyan);
}
.kpi-icon svg { width: 15px; height: 15px; }
.kpi-value {
    margin-top: 14px;
    font-family: var(--font-heading);
    font-size: 1.8rem;
    font-weight: 600;
    line-height: 1.05;
    letter-spacing: -0.025em;
    color: var(--text-primary);
    font-variant-numeric: tabular-nums;
    white-space: nowrap;
}
.kpi-unit {
    margin-left: 3px;
    font-family: var(--font-body);
    font-size: 0.8rem;
    font-weight: 500;
    letter-spacing: 0;
    color: var(--text-muted);
}
.kpi-foot {
    margin-top: 7px;
    font-size: 0.72rem;
    line-height: 1.5;
    color: var(--text-faint);
}
.kpi-foot b { color: var(--text-muted); font-weight: 600; }

/* ----------------------------------------------------------- read strip */
.read-strip {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    margin-top: 10px;
    border: 1px solid var(--border);
    border-radius: 16px;
    background: rgba(14, 22, 38, 0.55);
    overflow: hidden;
}
.read-item { padding: 15px 18px 16px; border-left: 1px solid var(--border); }
.read-item:first-child { border-left: none; }
.read-label {
    font-size: 0.61rem;
    font-weight: 700;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: var(--text-faint);
}
.read-value {
    display: block;
    margin-top: 6px;
    font-family: var(--font-heading);
    font-size: 1.08rem;
    font-weight: 600;
    letter-spacing: -0.01em;
    color: var(--text-primary);
}
.read-note {
    display: block;
    margin-top: 4px;
    font-size: 0.74rem;
    line-height: 1.5;
    color: var(--text-muted);
}

/* ----------------------------------------------------------- section head */
.section-head {
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    gap: 24px;
    margin: 34px 4px 16px;
}
.section-kicker {
    font-size: 0.63rem;
    font-weight: 700;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: var(--cyan);
}
.section-title {
    margin: 6px 0 0;
    font-family: var(--font-heading);
    font-size: 1.42rem;
    font-weight: 600;
    letter-spacing: -0.02em;
    color: var(--text-primary);
}
.section-note {
    max-width: 400px;
    font-size: 0.76rem;
    line-height: 1.55;
    text-align: right;
    color: var(--text-faint);
}

/* ------------------------------------------------------------- chart card */
[class*="st-key-chart-"] {
    position: relative;
    height: 100%;
    padding: 19px 20px 15px;
    border: 1px solid var(--border);
    border-radius: 18px;
    background: linear-gradient(180deg, rgba(18, 29, 48, 0.74) 0%, rgba(11, 20, 36, 0.88) 100%);
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.025);
    transition: border-color 0.35s var(--ease), box-shadow 0.35s var(--ease);
}
[class*="st-key-chart-"]:hover {
    border-color: var(--border-strong);
    box-shadow:
        inset 0 1px 0 rgba(255, 255, 255, 0.03),
        0 30px 70px -48px rgba(76, 201, 240, 0.55);
}
[class*="st-key-chart-"]::before {
    content: "";
    position: absolute;
    top: -1px;
    left: 26px;
    right: 26px;
    height: 1px;
    background: linear-gradient(
        90deg,
        transparent,
        rgba(245, 185, 66, 0.55),
        rgba(76, 201, 240, 0.40),
        transparent
    );
    transform: scaleX(0.35);
    transform-origin: left;
    opacity: 0.55;
}
[class*="st-key-chart-"] [data-testid="stVerticalBlock"] { gap: 0.5rem; }
[class*="st-key-chart-"] [data-testid="stPlotlyChart"] { margin-top: 2px; }

.card-head { padding-top: 2px; }
.card-eyebrow {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 0.62rem;
    font-weight: 700;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: var(--text-faint);
}
.card-eyebrow .idx {
    color: var(--amber);
    font-family: var(--font-heading);
    letter-spacing: 0.04em;
}
.card-title {
    margin: 5px 0 0;
    font-family: var(--font-heading);
    font-size: 1.16rem;
    font-weight: 600;
    line-height: 1.32;
    letter-spacing: -0.015em;
    color: var(--text-primary);
}
.card-meta {
    margin-top: 4px;
    font-size: 0.72rem;
    color: var(--cyan);
    opacity: 0.82;
}

.insight {
    display: flex;
    align-items: flex-start;
    gap: 12px;
    padding: 11px 13px;
    border: 1px solid rgba(76, 201, 240, 0.12);
    border-left: 2px solid var(--amber);
    border-radius: 10px;
    background: rgba(76, 201, 240, 0.045);
}
.insight-label {
    flex: 0 0 auto;
    padding-top: 2px;
    font-size: 0.59rem;
    font-weight: 700;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--amber);
}
.insight-text {
    font-size: 0.8rem;
    line-height: 1.62;
    color: #B9C7DA;
}

.footer-note {
    margin-top: 30px;
    padding-top: 18px;
    border-top: 1px solid var(--border);
    font-size: 0.7rem;
    color: var(--text-faint);
    text-align: center;
    line-height: 1.7;
}
.footer-note b { color: var(--text-muted); font-weight: 600; }

:focus-visible {
    outline: 2px solid rgba(245, 185, 66, 0.75);
    outline-offset: 2px;
    border-radius: 6px;
}

/* --------------------------------------------------------------- animation */
@keyframes hero-in {
    from { opacity: 0; transform: translateY(16px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes reveal-up {
    from { opacity: 0; transform: translateY(18px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes chart-in {
    from { opacity: 0; transform: translateY(16px) scale(0.985); }
    to { opacity: 1; transform: translateY(0) scale(1); }
}
@keyframes accent-sweep {
    from { transform: scaleX(0.18); opacity: 0.2; }
    to { transform: scaleX(1); opacity: 0.7; }
}

.hero-eyebrow { animation: hero-in 0.7s var(--ease) 0.05s both; }
.hero h1 { animation: hero-in 0.8s var(--ease) 0.14s both; }
.hero-sub { animation: hero-in 0.8s var(--ease) 0.22s both; }
.hero-meta { animation: hero-in 0.8s var(--ease) 0.30s both; }

@supports (animation-timeline: view()) {
    @media (prefers-reduced-motion: no-preference) {
        .kpi-reveal,
        .read-strip,
        .section-head {
            animation: reveal-up linear both;
            animation-timeline: view();
            animation-range: entry 8% cover 30%;
        }
        [class*="st-key-chart-"] {
            animation: chart-in linear both;
            animation-timeline: view();
            animation-range: entry 8% cover 30%;
        }
        [class*="st-key-chart-"]::before {
            animation: accent-sweep linear both;
            animation-timeline: view();
            animation-range: entry 0% cover 18%;
        }
    }
}

/* ---------------------------------------------------------------- tablet */
@media (max-width: 1120px) {
    .st-key-row-kpi [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {
        min-width: calc(50% - 16px);
    }
    .st-key-row-map [data-testid="stHorizontalBlock"] > [data-testid="stColumn"],
    .st-key-row-split [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {
        min-width: 100%;
    }
    .section-head {
        flex-direction: column;
        align-items: flex-start;
        gap: 7px;
    }
    .section-note { max-width: 100%; text-align: left; }
}

/* ---------------------------------------------------------------- mobile */
@media (max-width: 820px) {
    .block-container,
    [data-testid="stMainBlockContainer"] {
        padding-top: 3.2rem;
        padding-left: 0.9rem;
        padding-right: 0.9rem;
    }
    .hero { padding: 28px 22px 26px; border-radius: 20px; }
    .hero h1 { font-size: clamp(1.9rem, 8vw, 2.6rem); }
    .hero-sub { font-size: 0.94rem; }
    .read-strip { grid-template-columns: 1fr; }
    .read-item {
        border-left: none;
        border-top: 1px solid var(--border);
    }
    .read-item:first-child { border-top: none; }
    .section-head {
        flex-direction: column;
        align-items: flex-start;
        gap: 7px;
    }
    .section-note { text-align: left; }
    [class*="st-key-chart-"] { padding: 16px 14px 12px; border-radius: 15px; }
    [data-testid="stHorizontalBlock"] { flex-wrap: wrap; }
    .st-key-row-kpi [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {
        min-width: 100%;
    }
    .kpi-value { font-size: 1.7rem; }
}

@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation-duration: 0.001ms !important;
        animation-delay: 0ms !important;
        transition-duration: 0.001ms !important;
    }
}
"""


def apply_custom_theme() -> None:
    st.markdown(f"<style>{_CSS}</style>", unsafe_allow_html=True)


def style_plotly_fig(
    fig,
    *,
    height: int = 400,
    xaxis_title: str = "",
    yaxis_title: str = "",
    is_geo: bool = False,
    showlegend: bool = True,
    hovermode: str = "closest",
    margin: dict | None = None,
):
    """Styling Plotly terpusat. Pakai st.plotly_chart(theme=None) agar tidak ditimpa tema Streamlit."""
    fig.update_layout(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family=FONT_BODY, size=12, color=THEME_PALETTE["text_muted"]),
        colorway=THEME_PALETTE["discrete_colors"],
        showlegend=showlegend,
        hovermode=hovermode,
        hoverlabel=dict(
            bgcolor=THEME_PALETTE["bg_card_alt"],
            bordercolor=THEME_PALETTE["border_strong"],
            font=dict(family=FONT_BODY, size=12, color=THEME_PALETTE["text_primary"]),
        ),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            x=0,
            bgcolor="rgba(0,0,0,0)",
            font=dict(size=10, color=THEME_PALETTE["text_muted"]),
        ),
        margin=margin or dict(l=6, r=6, t=10, b=6),
    )

    if is_geo:
        fig.update_geos(
            bgcolor="rgba(0,0,0,0)",
            landcolor="#102033",
            lakecolor=THEME_PALETTE["bg_main"],
            subunitcolor=THEME_PALETTE["border"],
            countrycolor=THEME_PALETTE["border"],
            coastlinecolor=THEME_PALETTE["border"],
            showlakes=True,
            showframe=False,
        )
    else:
        fig.update_xaxes(
            title_text=xaxis_title,
            showgrid=False,
            zeroline=False,
            linecolor=THEME_PALETTE["border"],
            tickfont=dict(size=10.5, color=THEME_PALETTE["text_faint"]),
            title_font=dict(size=10.5, color=THEME_PALETTE["text_muted"]),
            automargin=True,
        )
        fig.update_yaxes(
            title_text=yaxis_title,
            gridcolor=THEME_PALETTE["grid"],
            zeroline=False,
            linecolor="rgba(0,0,0,0)",
            tickfont=dict(size=10.5, color=THEME_PALETTE["text_faint"]),
            title_font=dict(size=10.5, color=THEME_PALETTE["text_muted"]),
            automargin=True,
        )

    return fig


def style_colorbar(
    fig,
    title: str,
    *,
    length: float = 0.66,
    x: float = 1.0,
    tickformat: str | None = None,
):
    fig.update_coloraxes(
        colorbar=dict(
            title=dict(
                text=title,
                side="top",
                font=dict(size=9.5, color=THEME_PALETTE["text_muted"]),
            ),
            thickness=8,
            len=length,
            x=x,
            xpad=6,
            outlinewidth=0,
            tickfont=dict(size=9.5, color=THEME_PALETTE["text_faint"]),
            tickformat=tickformat,
            bgcolor="rgba(0,0,0,0)",
        )
    )
    return fig
