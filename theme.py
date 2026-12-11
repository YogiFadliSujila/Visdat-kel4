"""Design system: Editorial Light.

Permukaan kertas, tinta hitam, satu aksen oranye, dan teal sebagai warna data
sekunder. Nilai warna harus sinkron dengan .streamlit/config.toml (tema native).
"""

import streamlit as st

THEME_PALETTE = {
    "bg_main": "#F7F5F0",
    "bg_card": "#FFFFFF",
    "bg_card_alt": "#FCFAF5",
    "bg_soft": "#F1EDE4",
    "border": "#E2DCCF",
    "border_strong": "#CFC6B5",
    "text_primary": "#141414",
    "text_muted": "#5F5A52",
    "text_soft": "#6B655C",
    "orange": "#E4572E",
    "orange_ink": "#C2410C",
    "teal": "#0F766E",
    "teal_soft": "#5FA79B",
    "ochre": "#B7791F",
    "slate": "#3F6C8E",
    "plum": "#7E4E65",
    "negative": "#B42318",
    "grid": "#E9E3D7",
    "discrete_colors": ["#E4572E", "#0F766E", "#B7791F", "#3F6C8E", "#7E4E65"],
    "sequential_scale": ["#F4EDE0", "#E4CFA9", "#D9B483", "#C99665", "#B87A4C"],
    "heat_scale": ["#F7F2E8", "#EFE2CA", "#E4CFA9", "#D9B483", "#C99665", "#B87A4C"],
    "treemap_scale": ["#F4EDE0", "#E8D6B5", "#D9B483", "#C99665", "#B87A4C"],
    "discount_scale": ["#0F766E", "#B7791F", "#E4572E"],
}

FONT_BODY = "'Inter', 'Segoe UI', sans-serif"
FONT_HEADING = "'Newsreader', Georgia, serif"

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
        radial-gradient(1000px 520px at 10% -10%, rgba(228, 87, 46, 0.045), transparent 62%),
        radial-gradient(900px 480px at 90% -5%, rgba(15, 118, 110, 0.040), transparent 60%),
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
::-webkit-scrollbar-track { background: var(--bg-main); }
::-webkit-scrollbar-thumb {
    background: #D8D0C2;
    border: 2px solid var(--bg-main);
    border-radius: 999px;
}
::-webkit-scrollbar-thumb:hover { background: #C4BAA8; }
::selection { background: rgba(228, 87, 46, 0.18); color: var(--text-primary); }

/* ---------------------------------------------------------------- sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #FCFAF5 0%, #F8F4EC 100%);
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
    background-color: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 8px;
    transition: border-color 0.2s ease, box-shadow 0.2s ease;
}
[data-testid="stSidebar"] .stMultiSelect div[data-rac]:hover,
[data-testid="stSidebar"] .stMultiSelect div[data-rac]:focus-within {
    border-color: var(--border-strong);
    box-shadow: 0 0 0 3px rgba(228, 87, 46, 0.07);
}
[data-testid="stSidebar"] [data-tag] {
    background-color: #FDF1EB !important;
    border: 1px solid #F3CDBD !important;
    border-radius: 4px !important;
    color: var(--orange-ink) !important;
}
[data-testid="stSidebar"] [data-tag] span,
[data-testid="stSidebar"] [data-tag] button { color: var(--orange-ink) !important; }
[data-testid="stSidebar"] [data-tag] button:hover {
    background-color: #F7D9CC !important;
    border-radius: 3px;
}
[data-testid="stSidebar"] .stMultiSelect input::placeholder { color: #8A8379; }
[data-testid="stTooltipIcon"] svg { color: var(--text-soft); }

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
    border-radius: 6px;
    font-family: var(--font-heading);
    font-size: 1rem;
    font-weight: 600;
    color: #FFFFFF;
    background: var(--orange);
    box-shadow: 0 8px 18px -12px rgba(228, 87, 46, 0.8);
}
.side-title {
    font-family: var(--font-heading);
    font-size: 1.16rem;
    font-weight: 600;
    letter-spacing: -0.01em;
    color: var(--text-primary);
}
.side-sub {
    margin-top: 1px;
    font-size: 0.7rem;
    color: var(--text-soft);
}

.filter-label {
    margin: 18px 0 5px;
    font-size: 0.61rem;
    font-weight: 700;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: var(--text-muted);
}
.filter-label:first-of-type { margin-top: 8px; }

.side-meta {
    margin-top: 18px;
    padding: 13px 14px;
    border: 1px solid var(--border);
    border-radius: 8px;
    background: var(--bg-card);
}
.side-meta-title {
    margin-bottom: 8px;
    font-size: 0.61rem;
    font-weight: 700;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: var(--orange-ink);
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
    padding: 40px 44px 32px;
    margin-bottom: 6px;
    border: 1px solid var(--border);
    border-radius: 10px;
    background: linear-gradient(180deg, #FFFDFA 0%, #FCFAF5 100%);
    box-shadow:
        0 1px 0 rgba(20, 20, 20, 0.02),
        0 26px 56px -44px rgba(20, 20, 20, 0.28);
}
.hero::before {
    content: "";
    position: absolute;
    inset: 0;
    z-index: -1;
    background-image:
        linear-gradient(rgba(20, 20, 20, 0.035) 1px, transparent 1px),
        linear-gradient(90deg, rgba(20, 20, 20, 0.035) 1px, transparent 1px);
    background-size: 46px 46px;
    -webkit-mask-image: radial-gradient(120% 110% at 16% 0%, #000 14%, transparent 70%);
    mask-image: radial-gradient(120% 110% at 16% 0%, #000 14%, transparent 70%);
    pointer-events: none;
}
.hero::after {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    width: 132px;
    height: 3px;
    background: var(--orange);
}
.hero-eyebrow {
    display: inline-flex;
    align-items: center;
    gap: 10px;
    padding: 0;
    border: none;
    background: none;
    color: var(--orange-ink);
    font-size: 0.66rem;
    font-weight: 600;
    letter-spacing: 0.18em;
    text-transform: uppercase;
}
.hero-eyebrow::before {
    content: "";
    width: 20px;
    height: 1px;
    background: var(--orange);
}
.hero h1 {
    max-width: 900px;
    margin: 18px 0 14px;
    font-family: var(--font-heading);
    font-size: clamp(2.15rem, 3.9vw, 3.35rem);
    font-weight: 600;
    line-height: 1.03;
    letter-spacing: -0.02em;
    color: var(--text-primary);
}
.hero-sub {
    max-width: 720px;
    margin: 0;
    font-size: 1rem;
    line-height: 1.7;
    color: var(--text-muted);
}
.hero-sub b { color: var(--text-primary); font-weight: 600; }
.hero-meta {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0;
    margin-top: 24px;
    padding-top: 15px;
    border-top: 1px solid var(--border);
}
.meta-item {
    padding: 0 15px;
    border-left: 1px solid var(--border);
    font-size: 0.66rem;
    font-weight: 500;
    letter-spacing: 0.1em;
    line-height: 1.7;
    text-transform: uppercase;
    color: var(--text-soft);
    white-space: nowrap;
}
.meta-item:first-child { padding-left: 0; border-left: none; }
.meta-item b {
    color: var(--text-primary);
    font-weight: 600;
    letter-spacing: 0;
}

/* -------------------------------------------------------------------- kpi */
.kpi-reveal { height: 100%; }
.kpi-card {
    position: relative;
    height: 100%;
    min-height: 138px;
    padding: 17px 17px 15px;
    border: 1px solid var(--border);
    border-radius: 8px;
    background: var(--bg-card);
    box-shadow: 0 14px 30px -27px rgba(20, 20, 20, 0.30);
    transition:
        transform 0.3s var(--ease),
        border-color 0.3s var(--ease),
        box-shadow 0.3s var(--ease);
}
.kpi-card::before {
    content: "";
    position: absolute;
    top: -1px;
    left: 17px;
    width: 38px;
    height: 2px;
    background: var(--orange);
}
.kpi-card:hover {
    transform: translateY(-2px);
    border-color: #D9A995;
    box-shadow: 0 20px 40px -30px rgba(20, 20, 20, 0.35);
}
.kpi-top {
    display: block;
    padding-right: 38px;
}
.kpi-label {
    display: block;
    font-size: 0.62rem;
    font-weight: 700;
    letter-spacing: 0.13em;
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
    border: 1px solid var(--border);
    border-radius: 7px;
    background: var(--bg-soft);
    color: var(--teal);
}
.kpi-icon svg { width: 15px; height: 15px; }
.kpi-value {
    margin-top: 14px;
    font-family: var(--font-body);
    font-size: 1.82rem;
    font-weight: 600;
    line-height: 1.05;
    letter-spacing: -0.03em;
    color: var(--text-primary);
    font-variant-numeric: tabular-nums;
    white-space: nowrap;
}
.kpi-unit {
    margin-left: 3px;
    font-size: 0.76rem;
    font-weight: 500;
    letter-spacing: 0;
    color: var(--text-muted);
}
.kpi-foot {
    margin-top: 7px;
    font-size: 0.72rem;
    line-height: 1.5;
    color: var(--text-soft);
}
.kpi-foot b { color: var(--text-muted); font-weight: 600; }

/* ------------------------------------------------------------ read strip */
.read-strip {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    margin-top: 12px;
    border: 1px solid var(--border);
    border-radius: 8px;
    background: var(--bg-card);
    overflow: hidden;
}
.read-item { padding: 15px 18px 16px; border-left: 1px solid var(--border); }
.read-item:first-child { border-left: none; }
.read-label {
    font-size: 0.60rem;
    font-weight: 700;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: var(--orange-ink);
}
.read-value {
    display: block;
    margin-top: 6px;
    font-family: var(--font-heading);
    font-size: 1.14rem;
    font-weight: 600;
    letter-spacing: -0.01em;
    color: var(--text-primary);
}
.read-note {
    display: block;
    margin-top: 4px;
    font-size: 0.73rem;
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
    padding-top: 22px;
    border-top: 1px solid var(--border);
}
.section-kicker {
    font-size: 0.62rem;
    font-weight: 700;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: var(--orange-ink);
}
.section-title {
    margin: 6px 0 0;
    font-family: var(--font-heading);
    font-size: 1.56rem;
    font-weight: 600;
    letter-spacing: -0.015em;
    color: var(--text-primary);
}
.section-note {
    max-width: 400px;
    font-size: 0.75rem;
    line-height: 1.55;
    text-align: right;
    color: var(--text-soft);
}

/* ------------------------------------------------------------- chart card */
[class*="st-key-chart-"] {
    position: relative;
    height: 100%;
    padding: 19px 20px 15px;
    border: 1px solid var(--border);
    border-radius: 8px;
    background: var(--bg-card);
    box-shadow: 0 18px 40px -36px rgba(20, 20, 20, 0.30);
    transition: border-color 0.3s var(--ease), box-shadow 0.3s var(--ease);
}
[class*="st-key-chart-"]:hover {
    border-color: #D9A995;
    box-shadow: 0 26px 54px -40px rgba(20, 20, 20, 0.35);
}
[class*="st-key-chart-"]::before {
    content: "";
    position: absolute;
    top: -1px;
    left: 24px;
    right: 24px;
    height: 1px;
    background: linear-gradient(90deg, var(--orange), rgba(228, 87, 46, 0.10));
    transform: scaleX(0.35);
    transform-origin: left;
    opacity: 0.75;
}
[class*="st-key-chart-"] [data-testid="stVerticalBlock"] { gap: 0.5rem; }
[class*="st-key-chart-"] [data-testid="stPlotlyChart"] { margin-top: 2px; }

/* Root treemap bawaan Plotly tetap #444 saat colorscale dipakai; samakan dengan kartu. */
[class*="st-key-chart-treemap"] .js-plotly-plot .treemaplayer path[style*="rgb(68, 68, 68)"] {
    fill: var(--bg-card) !important;
}

.card-head { padding-top: 2px; }
.card-eyebrow {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 0.60rem;
    font-weight: 700;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: var(--text-muted);
}
.card-eyebrow .idx {
    color: var(--orange-ink);
    font-family: var(--font-heading);
    font-size: 0.72rem;
    letter-spacing: 0.04em;
}
.card-title {
    margin: 5px 0 0;
    font-family: var(--font-heading);
    font-size: 1.24rem;
    font-weight: 600;
    line-height: 1.28;
    letter-spacing: -0.01em;
    color: var(--text-primary);
}
.card-meta {
    margin-top: 4px;
    font-size: 0.71rem;
    color: var(--teal);
}

.insight {
    display: flex;
    align-items: flex-start;
    gap: 12px;
    padding: 11px 13px;
    border: 1px solid #F3D9CC;
    border-left: 2px solid var(--orange);
    border-radius: 6px;
    background: #FBF1EA;
}
.insight-label {
    flex: 0 0 auto;
    padding-top: 2px;
    font-size: 0.58rem;
    font-weight: 700;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: var(--orange-ink);
}
.insight-text {
    font-size: 0.79rem;
    line-height: 1.62;
    color: #4A453E;
}

.footer-note {
    margin-top: 30px;
    padding-top: 18px;
    border-top: 1px solid var(--border);
    font-size: 0.7rem;
    color: var(--text-soft);
    text-align: center;
    line-height: 1.7;
}
.footer-note b { color: var(--text-muted); font-weight: 600; }

:focus-visible {
    outline: 2px solid rgba(228, 87, 46, 0.65);
    outline-offset: 2px;
    border-radius: 4px;
}

/* --------------------------------------------------------------- animation */
@keyframes hero-in {
    from { opacity: 0; transform: translateY(12px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes reveal-up {
    from { opacity: 0; transform: translateY(14px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes chart-in {
    from { opacity: 0; transform: translateY(14px) scale(0.992); }
    to { opacity: 1; transform: translateY(0) scale(1); }
}
@keyframes accent-sweep {
    from { transform: scaleX(0.18); opacity: 0.25; }
    to { transform: scaleX(1); opacity: 0.75; }
}

.hero-eyebrow { animation: hero-in 0.6s var(--ease) 0.05s both; }
.hero h1 { animation: hero-in 0.7s var(--ease) 0.12s both; }
.hero-sub { animation: hero-in 0.7s var(--ease) 0.20s both; }
.hero-meta { animation: hero-in 0.7s var(--ease) 0.28s both; }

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
    .hero { padding: 28px 22px 24px; border-radius: 8px; }
    .hero h1 { font-size: clamp(2rem, 8vw, 2.7rem); }
    .hero-sub { font-size: 0.94rem; }
    .hero-meta { gap: 0; }
    .meta-item {
        border-left: none;
        padding: 0 12px 0 0;
        font-size: 0.61rem;
    }
    .meta-item:not(:last-child)::after {
        content: "·";
        margin-left: 10px;
        color: var(--border-strong);
    }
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
    [class*="st-key-chart-"] { padding: 16px 14px 12px; border-radius: 6px; }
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
            bgcolor=THEME_PALETTE["bg_card"],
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
            showgrid=False,
            zeroline=False,
            linecolor="#D8D0C2",
            tickfont=dict(size=10.5, color=THEME_PALETTE["text_soft"]),
            title_font=dict(size=10.5, color=THEME_PALETTE["text_muted"]),
            automargin=True,
        )
        fig.update_yaxes(
            title_text=yaxis_title,
            gridcolor=THEME_PALETTE["grid"],
            zeroline=False,
            linecolor="rgba(0,0,0,0)",
            tickfont=dict(size=10.5, color=THEME_PALETTE["text_soft"]),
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
            tickfont=dict(size=9.5, color=THEME_PALETTE["text_soft"]),
            tickformat=tickformat,
            bgcolor="rgba(0,0,0,0)",
        )
    )
    return fig
