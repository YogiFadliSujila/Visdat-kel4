"""Design system "Ledger": palet, CSS global, dan styling Plotly.

Tampilan meniru dashboard keuangan modern: bingkai putih membulat di atas latar
abu-abu, sidebar navigasi di kiri, area konten abu-abu muda berisi kartu putih,
serta aksen lime / oranye / kuning dengan tekstur garis miring. Nilai warna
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
    "gray_bar": "#EFEFEF",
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

# Warna per moda: konsisten di box plot, goal tracker, dan legenda.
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

html, body, .stApp, [data-testid="stAppViewContainer"] {
    font-family: var(--font-body);
    -webkit-font-smoothing: antialiased;
}
.stApp { background: var(--bg-page); color: var(--text-primary); }
[data-testid="stAppViewContainer"] { background: transparent; }
[data-testid="stHeader"] { background: transparent; height: 0; }
footer { visibility: hidden; }
.stDeployButton { display: none; }
[data-testid="stToolbar"], #MainMenu,
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"],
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
    font-size: 1.1rem;
    color: #1E1E1E;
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
.nav-item .chev { margin-left: auto; width: 16px; height: 16px; }
.nav-sub {
    display: flex;
    flex-direction: column;
    gap: 2px;
    margin: -2px 0 4px 38px;
    padding-left: 18px;
    border-left: 1.5px solid #E2E2E2;
}
.nav-sub a {
    position: relative;
    display: flex;
    align-items: center;
    gap: 10px;
    height: 38px;
    font-size: 1rem;
    color: #2A2A2A;
}
.nav-sub a::before {
    content: "";
    position: absolute;
    left: -18px;
    top: 50%;
    width: 12px;
    border-top: 1.5px solid #E2E2E2;
}
.nav-badge {
    display: inline-grid;
    place-items: center;
    min-width: 26px;
    height: 26px;
    padding: 0 6px;
    border-radius: 999px;
    font-size: 0.75rem;
    color: #FFFFFF;
    background: #141414;
}
.nav-divider { height: 1px; margin: 22px 18px; background: #E8E8E8; }

.st-key-side-cta {
    margin-top: 48px;
    padding: 18px;
    border: 1px solid #ECECEC;
    border-radius: 16px;
    background: #FFFFFF;
}
.st-key-side-cta [data-testid="stVerticalBlock"] { gap: 14px; }
.cta-icon {
    display: grid;
    place-items: center;
    width: 40px;
    height: 40px;
    border-radius: 50%;
    color: #FFFFFF;
    background: #141414;
}
.cta-icon svg { width: 20px; height: 20px; }
.cta-title { margin-top: 14px; font-size: 1.45rem; font-weight: 500; letter-spacing: -0.01em; }
.cta-text { margin-top: 8px; font-size: 1rem; line-height: 1.5; color: #2F2F2F; }
.st-key-side-cta .stDownloadButton button {
    width: 100%;
    height: 48px;
    border: none;
    border-radius: 10px;
    color: #FFFFFF;
    background: #141414;
}
.st-key-side-cta .stDownloadButton button p { font-size: 1.02rem; color: #FFFFFF; }
.st-key-side-cta .stDownloadButton button:hover,
.st-key-side-cta .stDownloadButton button:focus:not(:active) { background: #2A2A2A; color: #FFFFFF; }
.side-foot {
    display: flex;
    align-items: center;
    gap: 12px;
    margin: 26px 0 0 14px;
    font-size: 1.08rem;
    color: #1E1E1E;
}
.side-foot svg { width: 20px; height: 20px; }

/* ---------------------------------------------------------------- topbar */
.st-key-topbar [data-testid="stHorizontalBlock"] { align-items: center; gap: 12px; }
.st-key-search input {
    height: 54px;
    padding-left: 50px !important;
    font-size: 1rem;
    background:
        url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='20' height='20' viewBox='0 0 24 24' fill='none' stroke='%23141414' stroke-width='1.8' stroke-linecap='round'%3E%3Ccircle cx='11' cy='11' r='6.5'/%3E%3Cpath d='m20 20-4.2-4.2'/%3E%3C/svg%3E")
        no-repeat 18px center,
        #FFFFFF !important;
}
.st-key-search [data-baseweb="input"] { height: 54px; }
.st-key-search [data-baseweb="input"],
.st-key-search [data-baseweb="base-input"] {
    border: none !important;
    border-radius: 12px !important;
    background: #FFFFFF !important;
}
.top-right { display: flex; align-items: center; justify-content: flex-end; gap: 12px; }
.icon-btn {
    display: grid;
    place-items: center;
    width: 54px;
    height: 54px;
    flex: 0 0 auto;
    border-radius: 12px;
    color: #141414;
    background: #FFFFFF;
}
.icon-btn svg { width: 22px; height: 22px; }
.user-chip {
    display: flex;
    align-items: center;
    gap: 12px;
    height: 54px;
    padding: 0 18px 0 12px;
    border-radius: 12px;
    background: #FFFFFF;
    min-width: 0;
}
.user-av {
    display: grid;
    place-items: center;
    width: 36px;
    height: 36px;
    flex: 0 0 auto;
    border-radius: 50%;
    font-size: 0.8rem;
    font-weight: 600;
    color: #FFFFFF;
    background: linear-gradient(140deg, #8BC34A, #141414);
}
.user-name { font-size: 0.95rem; line-height: 1.2; white-space: nowrap; }
.user-mail { font-size: 0.86rem; line-height: 1.2; color: var(--text-muted); white-space: nowrap; }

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
[class*="st-key-card-"] [data-testid="stPopover"] button {
    height: 40px;
    min-height: 40px;
    padding: 0 12px !important;
    border: 1px solid #E8E8E8 !important;
    border-radius: 10px !important;
}
[class*="st-key-card-"] [data-testid="stPopover"] button p { font-size: 0.92rem !important; }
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
.st-key-col-right [data-testid="stVerticalBlock"] { gap: 18px; }

.c-title { font-size: 1.45rem; font-weight: 400; letter-spacing: -0.01em; color: var(--text-primary); }
.c-sub { margin-top: 2px; font-size: 0.92rem; color: var(--text-faint); }
.c-head { display: flex; align-items: flex-start; justify-content: space-between; gap: 12px; }
.mini-btn {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    height: 40px;
    padding: 0 14px;
    border: 1px solid #E8E8E8;
    border-radius: 10px;
    font-size: 0.92rem;
    color: #141414;
    background: #FFFFFF;
    white-space: nowrap;
}
.mini-btn svg { width: 16px; height: 16px; }
.big-num {
    font-size: 3.05rem;
    font-weight: 500;
    line-height: 1.05;
    letter-spacing: -0.02em;
    color: var(--text-primary);
    font-variant-numeric: tabular-nums;
}
.big-num.md { font-size: 2.45rem; }
.legend { display: flex; flex-wrap: wrap; justify-content: flex-end; gap: 6px 14px; font-size: 0.88rem; color: #2A2A2A; }
.legend span { display: inline-flex; align-items: center; gap: 8px; }
.legend i { width: 12px; height: 12px; border-radius: 3px; }
.right-tools { display: flex; justify-content: flex-end; gap: 8px; }
.st-key-bal-chart [data-testid="stPopover"] { display: flex; justify-content: flex-end; }
.c-title { overflow-wrap: anywhere; }

/* balance card: chart + KPI stack */
.st-key-card-balance { padding: 0; overflow: hidden; }
.st-key-card-balance > [data-testid="stHorizontalBlock"] { gap: 0; align-items: stretch; }
.st-key-card-balance > [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] > [data-testid="stVerticalBlock"] { height: 100%; }
.st-key-bal-chart {
    position: relative;
    z-index: 1;
    height: 100%;
    padding: 26px 26px 10px;
    border-radius: 18px;
    background: #FFFFFF;
    box-shadow: 14px 0 30px -20px rgba(0, 0, 0, 0.22);
}
.st-key-bal-kpi { height: 100%; padding: 30px 26px; background: #FFFFFF; }
.kpi-stack { display: flex; flex-direction: column; gap: 40px; padding-top: 22px; }
.kpi-label { font-size: 1rem; color: #2A2A2A; }
.kpi-num { margin-top: 8px; font-size: 2.55rem; font-weight: 500; letter-spacing: -0.02em; font-variant-numeric: tabular-nums; }
.kpi-num small { margin-left: 4px; font-size: 1.1rem; font-weight: 400; color: var(--text-muted); }
.delta { display: inline-flex; align-items: center; gap: 5px; margin-top: 10px; font-size: 0.95rem; color: var(--text-faint); }
.delta b { font-weight: 400; }
.delta svg { width: 16px; height: 16px; }
.delta.up b, .delta.up svg { color: var(--lime-dark); }
.delta.down b, .delta.down svg { color: var(--orange-dark); }

/* fleet card */
.wallet { position: relative; height: 196px; margin: 8px -26px 0 0; overflow: hidden; }
.fleet-card {
    position: absolute;
    top: 0;
    left: 0;
    width: 78%;
    height: 196px;
    padding: 18px 16px;
    border-radius: 14px;
    color: #FFFFFF;
    background:
        repeating-linear-gradient(135deg, rgba(255,255,255,0.07) 0 2px, transparent 2px 9px),
        linear-gradient(140deg, #9CCB52 0%, #82B83E 100%);
}
.fleet-card.ghost { left: calc(78% + 12px); width: 60%; color: #5E5E5E; background: #F3F3F3; }
.fc-top { display: flex; justify-content: space-between; font-size: 0.86rem; }
.fc-brand { font-size: 1.02rem; font-weight: 700; font-style: italic; letter-spacing: 0.04em; }
.fc-chip {
    width: 34px;
    height: 26px;
    margin-top: 34px;
    border-radius: 5px;
    background: linear-gradient(135deg, #F3C9A6, #D99C74);
    box-shadow: inset 0 0 0 1px rgba(0,0,0,0.08);
}
.ghost .fc-chip { background: linear-gradient(135deg, #E9E9E9, #CFCFCF); }
.fc-num { margin-top: 22px; font-size: 1rem; letter-spacing: 0.06em; }
.fc-foot { display: flex; justify-content: space-between; margin-top: 4px; font-size: 0.86rem; opacity: 0.92; white-space: nowrap; }
.qa { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 10px; margin-top: 18px; }
.qa a { display: flex; flex-direction: column; align-items: center; gap: 10px; min-width: 0; font-size: 0.84rem; color: #1E1E1E; }
.qa .sq {
    display: grid;
    place-items: center;
    width: 100%;
    max-width: 66px;
    aspect-ratio: 1;
    border: 1px solid #E5E5E5;
    border-radius: 10px;
    transition: border-color 0.2s, transform 0.2s var(--ease);
}
.qa a:hover .sq { border-color: var(--lime); transform: translateY(-2px); }
.qa .sq svg { width: 24px; height: 24px; }
.qp-head { display: flex; justify-content: space-between; align-items: center; margin-top: 30px; font-size: 1rem; }
.qp-head svg { width: 18px; height: 18px; }
.qp { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 8px; margin-top: 16px; }
.qp div { display: flex; flex-direction: column; align-items: center; gap: 10px; font-size: 0.95rem; }
.qp .face {
    display: grid;
    place-items: center;
    width: 100%;
    max-width: 58px;
    aspect-ratio: 1;
    border-radius: 10px;
    font-weight: 600;
    color: #FFFFFF;
}

/* progress / hatch */
.bar-track { display: flex; height: 30px; margin-top: 26px; border-radius: 4px; background: #F2F2F2; overflow: hidden; }
.bar-fill { height: 100%; border-radius: 4px; background: var(--hatch), var(--lime); }
.bar-fill.orange { background: var(--hatch), var(--orange); }
.bar-fill.yellow { background: var(--hatch), var(--yellow); }
.bar-cap { display: flex; justify-content: space-between; margin-top: 8px; font-size: 0.98rem; }
.bar-cap span:last-child { color: var(--text-faint); }
.edit-ico svg { width: 22px; height: 22px; }

.tips { display: flex; justify-content: space-between; gap: 16px; }
.tips-text { max-width: 460px; margin-top: 10px; font-size: 0.98rem; line-height: 1.45; color: #1E1E1E; }
.tips-link { display: inline-flex; align-items: center; gap: 8px; margin-top: 22px; font-size: 1.05rem; }
.tips-link svg { width: 16px; height: 16px; }
.blocks { display: grid; grid-template-columns: repeat(4, 26px); grid-auto-rows: 26px; gap: 3px; flex: 0 0 auto; align-self: flex-end; }
.blocks i { border-radius: 4px; }
.blocks .g { background: var(--hatch), #B9DC7B; }
.blocks .gl { background: var(--hatch), #D7EBB3; }
.blocks .o { background: var(--hatch), #F9C190; }

/* cost analysis */
.seg { display: flex; gap: 3px; height: 30px; margin-top: 18px; }
.seg i { height: 100%; border-radius: 4px; background: var(--hatch), var(--c); }
.legend-list { display: flex; flex-direction: column; gap: 9px; margin-top: 26px; }
.legend-list div { display: flex; align-items: center; gap: 10px; font-size: 0.98rem; }
.legend-list i { width: 12px; height: 12px; flex: 0 0 auto; border-radius: 3px; }
.legend-list b { margin-left: auto; font-weight: 400; }

/* gauge */
.gauge { position: relative; width: 100%; max-width: 330px; margin: 18px auto 0; }
.gauge svg { display: block; width: 100%; height: auto; }
.gauge-val { position: absolute; left: 0; right: 0; bottom: 2px; text-align: center; font-size: 2.2rem; font-weight: 500; }
.gauge-cap { margin-top: 6px; text-align: center; font-size: 0.95rem; color: var(--text-faint); }
.foot-note { margin-top: 28px; font-size: 0.98rem; line-height: 1.4; color: #1E1E1E; }

/* goal tracker */
.goal-group { margin-top: 16px; font-size: 0.95rem; color: var(--text-faint); }
.goal { display: flex; gap: 12px; margin-top: 10px; }
.goal .thumb {
    display: grid;
    place-items: center;
    width: 50px;
    height: 50px;
    flex: 0 0 auto;
    border-radius: 8px;
    background: #F1F1F1;
}
.goal .thumb svg { width: 26px; height: 26px; }
.goal-body { flex: 1; min-width: 0; }
.goal-top { display: flex; justify-content: space-between; gap: 8px; font-size: 0.94rem; white-space: nowrap; }
.goal-top span:first-child { overflow: hidden; text-overflow: ellipsis; }
.goal-top span:last-child { font-size: 0.86rem; white-space: nowrap; }
.goal-top em { font-style: normal; color: var(--text-faint); }
.goal .bar-track { height: 18px; margin-top: 6px; }
.goal-cap { margin-top: 5px; font-size: 0.8rem; color: var(--text-faint); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }

/* transaction list */
.tx-head { display: flex; justify-content: space-between; margin-top: 16px; font-size: 0.95rem; color: var(--text-faint); }
.tx { display: flex; align-items: center; gap: 12px; padding: 9px 0; }
.tx .logo {
    display: grid;
    place-items: center;
    width: 40px;
    height: 40px;
    flex: 0 0 auto;
    border-radius: 9px;
    font-size: 0.9rem;
    font-weight: 700;
    color: #FFFFFF;
}
.tx .logo svg { width: 20px; height: 20px; }
.tx-body { flex: 1; min-width: 0; }
.tx-name { overflow: hidden; font-size: 0.98rem; white-space: nowrap; text-overflow: ellipsis; }
.tx-date { font-size: 0.84rem; color: var(--text-faint); }
.tx-amt { text-align: right; font-size: 0.98rem; white-space: nowrap; font-variant-numeric: tabular-nums; }
.tx-amt div:last-child { font-size: 0.84rem; }
.tx-amt .ok { color: var(--lime-dark); }
.tx-amt .bad { color: var(--orange-dark); }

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
    .bar-fill, .seg i { transform-origin: left; animation: grow 1s var(--ease) 0.2s both; }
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
