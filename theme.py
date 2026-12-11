"""Design system "Ledger": palet, CSS global, dan styling Plotly.

Bingkai putih membulat di atas latar abu-abu, sidebar navigasi di kiri, area
konten abu-abu muda berisi kartu putih, serta aksen lime / oranye / kuning
dengan tekstur garis miring. Nilai warna
harus sinkron dengan .streamlit/config.toml (tema native).
"""

import streamlit as st

THEME_PALETTE = {
    "bg_page": "#DCDCDC",
    "bg_frame": "#FFFFFF",
    "bg_main": "#F3F3F3",
    "bg_card": "#FFFFFF",
    "bg_soft": "#F4F4F4",
    "border": "#ECECEC",
    "border_strong": "#DADADA",
    "text_primary": "#141414",
    "text_muted": "#5E5E5E",
    "text_faint": "#9A9A9A",
    "lime": "#8BC34A",
    "lime_light": "#B5DA5E",
    "lime_dark": "#5F9E1F",
    "orange": "#F9A85B",
    "orange_dark": "#F07F2E",
    "yellow": "#F2E64C",
    "grid": "rgba(20, 20, 20, 0.06)",
    "discrete_colors": ["#8BC34A", "#F9A85B", "#F2E64C", "#5F9E1F", "#C9C9C9"],
    "sequential_scale": ["#EEF6E2", "#A6D35C", "#E3E64B", "#F9B85B", "#F07F2E"],
    "treemap_scale": ["#A6D35C", "#D9E64B", "#F9C45B", "#F07F2E"],
    "heat_scale": ["#8BC34A", "#C9DE4A", "#F9B85B", "#F07F2E"],
    "discount_scale": ["#8BC34A", "#F2E64C", "#F07F2E"],
    "trend_bar": "rgba(139, 195, 74, 0.38)",
    "trend_bar_line": "rgba(95, 158, 31, 0.45)",
    "trend_line": "#F07F2E",
}

# Warna per moda pada box plot.
MODE_COLORS = {
    "Same Day": "#F2E64C",
    "First Class": "#B5DA5E",
    "Second Class": "#8BC34A",
    "Standard Class": "#F9A85B",
}

FONT_BODY = "Geist, Inter, 'Segoe UI', sans-serif"
FONT_HEADING = "Geist, Inter, 'Segoe UI', sans-serif"

PLOTLY_CONFIG = {"displayModeBar": False, "responsive": True}

HATCH = "repeating-linear-gradient(135deg, rgba(255,255,255,0.32) 0 2px, transparent 2px 7px)"


def _root_vars() -> str:
    lines = []
    for key, value in THEME_PALETTE.items():
        if isinstance(value, str):
            lines.append(f"  --{key.replace('_', '-')}: {value};")
    lines.append(f"  --font-body: {FONT_BODY};")
    lines.append(f"  --hatch: {HATCH};")
    lines.append("  --ease: cubic-bezier(0.22, 1, 0.36, 1);")
    lines.append("  --frame-max: 1560px;")
    lines.append("  --frame-gap: 40px;")
    return ":root {\n" + "\n".join(lines) + "\n}"


_CSS = _root_vars() + """
* { box-sizing: border-box; }

html,
body,
.stApp,
[data-testid="stAppViewContainer"] {
    font-family: var(--font-body);
    -webkit-font-smoothing: antialiased;
}
.stApp { background: var(--bg-page); color: var(--text-primary); }
[data-testid="stAppViewContainer"] { background: transparent; }
[data-testid="stHeader"] { background: transparent; height: 0; }
footer { visibility: hidden; }
.stDeployButton { display: none; }
[data-testid="stToolbar"],
#MainMenu,
[data-testid="stSidebar"],
[data-testid="stSidebarCollapsedControl"],
[data-testid="stExpandSidebarButton"] { display: none !important; }

[data-testid="stMarkdownContainer"] { margin-bottom: 0 !important; }
[data-testid="stMarkdownContainer"] a,
[data-testid="stMarkdownContainer"] a:hover { color: inherit !important; text-decoration: none !important; }
[data-testid="stElementContainer"]:has(style) {
    position: absolute !important;
    width: 0;
    height: 0;
    margin: 0;
}

::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb {
    background: rgba(20, 20, 20, 0.16);
    border: 2px solid transparent;
    background-clip: padding-box;
    border-radius: 999px;
}
::selection { background: rgba(139, 195, 74, 0.28); }

/* ------------------------------------------------------------------ frame */
.block-container,
[data-testid="stMainBlockContainer"] {
    max-width: var(--frame-max);
    margin: var(--frame-gap) auto;
    padding: 0;
    border-radius: 40px;
    background: var(--bg-frame);
    box-shadow: 0 50px 90px -50px rgba(0, 0, 0, 0.35);
    overflow: hidden;
    flex-shrink: 0;
}
.st-key-shell > [data-testid="stHorizontalBlock"] { gap: 0; align-items: stretch; }
.st-key-shell > [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] > [data-testid="stVerticalBlock"] { height: 100%; }
.st-key-side { padding: 30px 26px 26px 28px; }
.st-key-main {
    height: 100%;
    padding: 26px 26px 28px;
    border-radius: 36px 0 0 36px;
    background: var(--bg-main);
}
.st-key-main [data-testid="stVerticalBlock"] { gap: 18px; }

/* --------------------------------------------------------------- sidebar */
.brand {
    display: flex;
    align-items: flex-start;
    margin: 2px 0 26px 4px;
    font-size: 1.55rem;
    font-weight: 600;
    letter-spacing: 0.02em;
    color: var(--text-primary);
}
.brand i {
    display: inline-block;
    width: 8px;
    height: 8px;
    margin: 4px 0 0 3px;
    border-radius: 50%;
    background: var(--lime);
}
.nav { display: flex; flex-direction: column; gap: 6px; }
.nav-item {
    position: relative;
    display: flex;
    align-items: center;
    gap: 14px;
    height: 58px;
    padding: 0 18px;
    border-radius: 14px;
    font-size: 1.02rem;
    color: #1E1E1E;
    white-space: nowrap;
    transition: background 0.2s ease;
}
.nav-item svg { width: 22px; height: 22px; flex: 0 0 auto; }
.nav-item:hover { background: #F6F6F6; }
.nav-item.active { background: #F2F2F2; }
.nav-item.active::before {
    content: "";
    position: absolute;
    left: -2px;
    top: 15px;
    bottom: 15px;
    width: 3px;
    border-radius: 3px;
    background: #141414;
}

/* ---------------------------------------------------------------- topbar */
.st-key-topbar [data-testid="stHorizontalBlock"] { align-items: center; gap: 12px; }

/* popover sebagai tombol putih */
[data-testid="stPopover"] button {
    height: 54px;
    min-height: 54px;
    padding: 0 18px !important;
    border: none !important;
    border-radius: 12px !important;
    color: #141414 !important;
    background: #FFFFFF !important;
}
[data-testid="stPopover"] button p { font-size: 1.05rem !important; }
[data-testid="stPopover"] button:hover { background: #FAFAFA !important; }
[data-testid="stPopoverBody"] {
    border: 1px solid #ECECEC !important;
    border-radius: 18px !important;
    box-shadow: 0 24px 48px -24px rgba(0, 0, 0, 0.3) !important;
}
.pop-title {
    font-size: 0.72rem;
    font-weight: 500;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--text-faint);
}
.stMultiSelect [data-tag] {
    border: 1px solid #D9EBC2 !important;
    border-radius: 8px !important;
    background: #EEF6E2 !important;
}
.stMultiSelect [data-tag] span,
.stMultiSelect [data-tag] button,
.stMultiSelect [data-tag] svg { color: #3F6E12 !important; }
label[data-testid="stWidgetLabel"] p { font-size: 0.86rem; color: var(--text-muted); }

/* ------------------------------------------------------------------ cards */
[class*="st-key-card-"] {
    height: 100%;
    padding: 24px 26px;
    border-radius: 18px;
    background: var(--bg-card);
}
[class*="st-key-row-"] > [data-testid="stHorizontalBlock"] { align-items: stretch; }
[class*="st-key-row-"] > [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] > [data-testid="stVerticalBlock"] { height: 100%; }
[data-testid="stLayoutWrapper"]:has(> [class*="st-key-card-"]) { flex: 1 1 auto; }
[class*="st-key-row-"] [data-testid="stLayoutWrapper"]:has(> [class*="st-key-card-"]):only-child { height: 100%; }
[class*="st-key-card-"] [data-testid="stVerticalBlock"] { gap: 10px; }


/* progress bergaris miring */
.bar-track { display: flex; height: 22px; margin-top: 16px; border-radius: 4px; background: #F2F2F2; overflow: hidden; }
.bar-fill { height: 100%; border-radius: 4px; background: var(--hatch), var(--lime); }
.bar-fill.orange { background: var(--hatch), var(--orange); }
.bar-fill.yellow { background: var(--hatch), var(--yellow); }

/* -------------------------------------------------------- analysis cards */
.sec-head { padding: 14px 4px 0; }
.sec-title { font-size: 2rem; font-weight: 400; letter-spacing: -0.02em; }
.sec-sub { margin-top: 4px; font-size: 0.95rem; color: var(--text-faint); }
.card-eyebrow { display: flex; align-items: center; gap: 10px; font-size: 0.86rem; color: var(--text-faint); }
.card-eyebrow .idx {
    display: inline-grid;
    place-items: center;
    min-width: 34px;
    height: 24px;
    padding: 0 8px;
    border-radius: 6px;
    font-size: 0.78rem;
    color: #3F6E12;
    background: #EEF6E2;
}
.card-title { margin-top: 6px; font-size: 1.3rem; font-weight: 400; line-height: 1.3; letter-spacing: -0.01em; }
.card-meta { margin-top: 2px; font-size: 0.88rem; color: var(--text-faint); }
.insight { display: flex; gap: 12px; padding: 12px 14px; border-radius: 12px; background: #F6F6F6; }
.insight-label {
    flex: 0 0 auto;
    height: fit-content;
    padding: 2px 9px;
    border-radius: 6px;
    font-size: 0.74rem;
    color: #FFFFFF;
    background: #141414;
}
.insight-text { font-size: 0.88rem; line-height: 1.6; color: #2F2F2F; }
.footer-note { padding: 6px 0 0; font-size: 0.8rem; line-height: 1.7; text-align: center; color: var(--text-faint); }
.footer-note b { font-weight: 500; color: var(--text-muted); }

:focus-visible { outline: 2px solid rgba(139, 195, 74, 0.7); outline-offset: 2px; }

@keyframes rise { from { opacity: 0; transform: translateY(12px); } to { opacity: 1; transform: none; } }
@keyframes grow { from { transform: scaleX(0); } to { transform: scaleX(1); } }
@media (prefers-reduced-motion: no-preference) {
    [class*="st-key-card-"] { animation: rise 0.6s var(--ease) both; }
    .bar-fill { transform-origin: left; animation: grow 1s var(--ease) 0.2s both; }
}

/* ------------------------------------------------------------- responsive */
@media (max-width: 1200px) {
    .st-key-shell > [data-testid="stHorizontalBlock"] > [data-testid="stColumn"]:first-child { display: none; }
    .st-key-main { border-radius: 0; }
    [data-testid="stHorizontalBlock"] { flex-wrap: wrap; }
    [class*="st-key-row-"] > [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] { min-width: 100%; }
}
@media (max-width: 760px) {
    :root { --frame-gap: 0px; }
    .block-container, [data-testid="stMainBlockContainer"] { border-radius: 0; }
    .st-key-main { padding: 14px; }
    .big-num { font-size: 2.3rem; }
}
@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after { animation-duration: 0.001ms !important; transition-duration: 0.001ms !important; }
}

/* sidebar: cakupan data */
.side-meta {
    margin-top: 40px;
    padding: 16px 18px;
    border: 1px solid #ECECEC;
    border-radius: 16px;
}
.side-meta-title {
    margin-bottom: 8px;
    font-size: 0.72rem;
    font-weight: 500;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--text-faint);
}
.side-meta-row { display: flex; justify-content: space-between; gap: 10px; padding: 5px 0; font-size: 0.86rem; color: var(--text-muted); white-space: nowrap; }
.side-meta-row b { font-weight: 500; color: var(--text-primary); }

/* kepala halaman */
.st-key-topbar [data-testid="stHorizontalBlock"] { align-items: center; gap: 12px; }
.page-title { font-size: 2.2rem; font-weight: 500; line-height: 1.1; letter-spacing: -0.02em; }
.page-sub { max-width: 760px; margin-top: 8px; font-size: 0.98rem; line-height: 1.5; color: var(--text-muted); }
.page-sub b { font-weight: 500; color: var(--text-primary); }

/* KPI stack */
.c-sub { font-size: 0.95rem; color: var(--text-faint); }
.kpi-stack { display: flex; flex-direction: column; justify-content: space-between; gap: 26px; height: 100%; padding: 6px 0; }
.kpi + .kpi { padding-top: 24px; border-top: 1px solid #F0F0F0; }
.kpi-label { font-size: 1rem; color: #2A2A2A; }
.kpi-num { margin-top: 6px; font-size: 2.35rem; font-weight: 500; line-height: 1.1; letter-spacing: -0.02em; font-variant-numeric: tabular-nums; }
.kpi-num small { margin-left: 6px; font-size: 1.05rem; font-weight: 400; color: var(--text-muted); }
.kpi-foot { margin-top: 8px; font-size: 0.92rem; line-height: 1.45; color: var(--text-faint); }
.st-key-card-kpi > [data-testid="stLayoutWrapper"], .st-key-card-kpi [data-testid="stElementContainer"] { height: 100%; }

/* temuan */
.find-value { margin-top: 10px; font-size: 1.85rem; font-weight: 500; letter-spacing: -0.02em; }
.find-note { margin-top: 12px; font-size: 0.95rem; line-height: 1.5; color: #2F2F2F; }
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
            bgcolor="#FFFFFF",
            bordercolor=THEME_PALETTE["border_strong"],
            font=dict(family=FONT_BODY, size=12, color=THEME_PALETTE["text_primary"]),
        ),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            x=0,
            bgcolor="rgba(0,0,0,0)",
            font=dict(size=12, color="#2A2A2A"),
        ),
        margin=margin or dict(l=6, r=6, t=10, b=6),
    )

    if is_geo:
        fig.update_geos(
            bgcolor="rgba(0,0,0,0)",
            landcolor="#F1F1F1",
            lakecolor="#FFFFFF",
            subunitcolor="#FFFFFF",
            countrycolor="#FFFFFF",
            coastlinecolor="#FFFFFF",
            showlakes=True,
            showframe=False,
        )
    else:
        fig.update_xaxes(
            title_text=xaxis_title,
            showgrid=False,
            zeroline=False,
            linecolor=THEME_PALETTE["border"],
            tickfont=dict(size=12, color=THEME_PALETTE["text_muted"]),
            title_font=dict(size=11, color=THEME_PALETTE["text_faint"]),
            automargin=True,
        )
        fig.update_yaxes(
            title_text=yaxis_title,
            gridcolor=THEME_PALETTE["grid"],
            zeroline=False,
            linecolor="rgba(0,0,0,0)",
            tickfont=dict(size=12, color=THEME_PALETTE["text_muted"]),
            title_font=dict(size=11, color=THEME_PALETTE["text_faint"]),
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
            title=dict(text=title, side="top", font=dict(size=10, color=THEME_PALETTE["text_muted"])),
            thickness=8,
            len=length,
            x=x,
            xpad=6,
            outlinewidth=0,
            tickfont=dict(size=10, color=THEME_PALETTE["text_faint"]),
            tickformat=tickformat,
            bgcolor="rgba(0,0,0,0)",
        )
    )
    return fig
