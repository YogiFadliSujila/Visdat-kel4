"""Komponen HTML bergaya "Ledger": sidebar, top bar, kartu ringkasan, dan kartu analisis."""

from __future__ import annotations

import math
from html import escape

import streamlit as st

_SVG = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{}</svg>'
)

_PATHS = {
    "grid": '<rect x="4" y="4" width="6.5" height="6.5" rx="1.6"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.6"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.6"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.6"/>',
    "user": '<circle cx="12" cy="8.5" r="3.8"/><path d="M4.5 20c.9-3.6 3.8-5.6 7.5-5.6s6.6 2 7.5 5.6"/>',
    "swap": '<path d="M4 8h15l-3.5-3.5"/><path d="M20 16H5l3.5 3.5"/>',
    "wallet": '<path d="M4 8.5 15.5 4l1.5 4"/><rect x="3.5" y="8" width="17" height="12" rx="2.5"/><path d="M16 14h4.5"/>',
    "budget": '<path d="M12 4.5c-4.2 0-7.5 2.7-7.5 6.5 0 2.2 1.2 4.1 3 5.3V20h3v-2h3v2h3v-3.7c1.1-.8 2-1.8 2.4-3H21v-4h-1.8A7.6 7.6 0 0 0 12 4.5z"/><circle cx="15.5" cy="10" r=".6" fill="currentColor"/>',
    "invest": '<rect x="4" y="6" width="16" height="14" rx="2.5"/><path d="M9 6V4.5h6V6"/><path d="m7.5 15.5 3-3 2.5 2 3.5-4"/>',
    "book": '<path d="M12 6.5c-1.8-1.4-4.6-2-8-2v13c3.4 0 6.2.6 8 2 1.8-1.4 4.6-2 8-2v-13c-3.4 0-6.2.6-8 2z"/><path d="M12 6.5v13"/>',
    "headset": '<path d="M4.5 14v-2a7.5 7.5 0 0 1 15 0v2"/><rect x="3.5" y="13" width="4" height="6" rx="1.5"/><rect x="16.5" y="13" width="4" height="6" rx="1.5"/><path d="M18.5 19c0 1.2-1.6 2-4 2H12"/>',
    "chev": '<path d="m7 10 5 5 5-5"/>',
    "chev-right": '<path d="m10 7 5 5-5 5"/>',
    "collapse": '<path d="m12 7-5 5 5 5"/><path d="m18 7-5 5 5 5"/>',
    "bell": '<path d="M6 16.5V11a6 6 0 1 1 12 0v5.5l1.5 1.5h-15z"/><path d="M10 20.5a2.2 2.2 0 0 0 4 0"/>',
    "settings": '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.6 1.6 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.6 1.6 0 0 0-1.8-.3 1.6 1.6 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.6 1.6 0 0 0-1-1.5 1.6 1.6 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.6 1.6 0 0 0 .3-1.8 1.6 1.6 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.6 1.6 0 0 0 1.5-1 1.6 1.6 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.6 1.6 0 0 0 1.8.3H9a1.6 1.6 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.6 1.6 0 0 0 1 1.5 1.6 1.6 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.6 1.6 0 0 0-.3 1.8V9a1.6 1.6 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.6 1.6 0 0 0-1.5 1z"/>',
    "bolt": '<path d="M13 3 5 13.5h6L10.5 21 19 10.5h-6z" fill="currentColor"/>',
    "bars": '<path d="M6 19v-6M10 19V9M14 19v-4M18 19V6"/>',
    "line": '<path d="M4 18h16"/><path d="m5 14 4-4 3 3 6-6"/>',
    "edit": '<path d="M15.5 5.5 18.5 8.5"/><path d="M5 19l1-4L16.5 4.5a2 2 0 0 1 3 3L9 18z"/>',
    "up": '<path d="m4 16 6-6 4 4 6-6"/><path d="M15 8h5v5"/>',
    "down": '<path d="m4 8 6 6 4-4 6 6"/><path d="M15 16h5v-5"/>',
    "dots-v": '<circle cx="12" cy="5.5" r="1" fill="currentColor"/><circle cx="12" cy="12" r="1" fill="currentColor"/><circle cx="12" cy="18.5" r="1" fill="currentColor"/>',
    "dots": '<circle cx="6" cy="12" r="1" fill="currentColor"/><circle cx="12" cy="12" r="1" fill="currentColor"/><circle cx="18" cy="12" r="1" fill="currentColor"/>',
    "trend": '<rect x="4" y="5" width="16" height="13" rx="2"/><path d="m7.5 14 3-3 2.5 2 3.5-4"/>',
    "map": '<path d="M9 4.5 3.5 6.5v13L9 17.5l6 2 5.5-2v-13L15 6.5z"/><path d="M9 4.5v13M15 6.5v13"/>',
    "heat": '<rect x="4" y="4" width="16" height="16" rx="2.5"/><path d="M4 9.5h16M4 14.5h16M9.5 4v16M14.5 4v16"/>',
    "box": '<rect x="5" y="8" width="5" height="8" rx="1"/><rect x="14" y="6" width="5" height="10" rx="1"/><path d="M7.5 4v4M7.5 16v4M16.5 3v3M16.5 16v4"/>',
    "sort": '<path d="M8 5v14M5 8l3-3 3 3"/><path d="M16 19V5M13 16l3 3 3-3"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "plus-sq": '<rect x="3.5" y="6" width="14" height="14" rx="2.5"/><path d="M7 3.5h11a2.5 2.5 0 0 1 2.5 2.5v11"/><path d="M10.5 10v6M7.5 13h6"/>',
    "bolt-o": '<path d="M13 3 5 13.5h6L10.5 21 19 10.5h-6z"/>',
    "plane": '<path d="M10.5 20.5 12 15l-6.5-1.5L4 11l7.6-.8L16 3.8c.8-.8 2.3-.5 2.6.5.2.6 0 1.3-.5 1.8l-4.6 4.5-.6 7.6-2.5 1.5"/>',
    "truck": '<path d="M3 6.5h11v9H3z"/><path d="M14 10h3.8l3.2 3.4v2.1h-7"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
    "package": '<rect x="4" y="7" width="16" height="13" rx="2"/><path d="M4 11h16M10 4h4l2 3H8z"/>',
    "chair": '<path d="M7 11V5.5A1.5 1.5 0 0 1 8.5 4h7A1.5 1.5 0 0 1 17 5.5V11"/><path d="M5 11h14v4H5z"/><path d="M7 15v5M17 15v5"/>',
    "clip": '<path d="M8 4h8v3H8z"/><rect x="5" y="5.5" width="14" height="15" rx="2"/><path d="M9 11h6M9 15h4"/>',
    "chip": '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M3 15h3M18 9h3M18 15h3"/>',
}

CATEGORY_LOGO = {
    "Furniture": ("chair", "#5F9E1F"),
    "Office Supplies": ("clip", "#F07F2E"),
    "Technology": ("chip", "#141414"),
}
MODE_ICON = {"Same Day": "bolt-o", "First Class": "plane", "Second Class": "truck", "Standard Class": "package"}
FACE_COLORS = ["#5F9E1F", "#F07F2E", "#141414", "#B5A400", "#8BC34A", "#6E6E6E"]


def icon(name: str) -> str:
    return _SVG.format(_PATHS[name])


def _html(markup: str) -> None:
    st.markdown(markup, unsafe_allow_html=True)


# ----------------------------------------------------------------- sidebar
def render_sidebar(n_states: int) -> None:
    _html(
        f"""
        <div class="brand">LOGIX<i></i></div>
        <nav class="nav" aria-label="Navigasi">
            <a class="nav-item active" href="#ringkasan" target="_self">{icon("grid")}Dashboard</a>
            <a class="nav-item" href="#kiriman" target="_self">{icon("user")}Pengiriman</a>
            <a class="nav-item" href="#analisis" target="_self">{icon("swap")}Analisis{icon("chev").replace("<svg", '<svg class="chev"', 1)}</a>
            <div class="nav-sub">
                <a href="#analisis" target="_self">Tren waktu</a>
                <a href="#peta" target="_self">Wilayah <span class="nav-badge">{n_states}</span></a>
                <a href="#profit" target="_self">Profitabilitas</a>
            </div>
            <a class="nav-item" href="#kategori" target="_self">{icon("wallet")}Kategori</a>
            <a class="nav-item" href="#moda" target="_self">{icon("budget")}Moda kirim</a>
            <a class="nav-item" href="#transaksi" target="_self">{icon("invest")}Transaksi</a>
            <div class="nav-divider"></div>
            <a class="nav-item" href="#analisis" target="_self">{icon("book")}Metodologi</a>
            <a class="nav-item" href="#sumber" target="_self">{icon("headset")}Sumber data</a>
        </nav>
        """
    )


def render_side_cta(n_rows: str) -> None:
    _html(
        f"""
        <span class="cta-icon">{icon("bolt")}</span>
        <div class="cta-title">Unduh data</div>
        <div class="cta-text">{n_rows} baris sesuai filter aktif, siap dianalisis lanjut dalam CSV.</div>
        """
    )


def render_side_foot() -> None:
    _html(f'<a class="side-foot" href="#ringkasan" target="_self">{icon("collapse")}Kembali ke atas</a>')


# ------------------------------------------------------------------ topbar
def render_top_icons() -> None:
    _html(
        f"""
        <div class="top-right" id="ringkasan">
            <span class="icon-btn" title="Notifikasi">{icon("bell")}</span>
            <span class="icon-btn" title="Pengaturan">{icon("settings")}</span>
            <span class="user-chip">
                <span class="user-av">K4</span>
                <span><div class="user-name">Kelompok 4</div><div class="user-mail">Visualisasi Data</div></span>
            </span>
        </div>
        """
    )


# ---------------------------------------------------------- balance card
def render_balance_head(total: str, sub: str) -> None:
    _html(f'<div class="big-num">{total}</div><div class="c-sub">{sub}</div>')


def render_balance_tools() -> None:
    _html(
        '<div class="legend" style="margin-top:14px">'
        '<span><i style="background:#F2E64C"></i>Profit bersih</span>'
        '<span><i style="background:#8BC34A"></i>Untung</span>'
        '<span><i style="background:#F9A85B"></i>Rugi</span>'
        "</div>"
    )


def render_kpi_stack(items: list[dict]) -> None:
    """items: dict(label, value, unit, delta(float|None), good_when_up)."""
    blocks = []
    for it in items:
        delta = it.get("delta")
        if delta is None:
            delta_html = f'<div class="delta">{it.get("note", "")}</div>'
        else:
            up = delta >= 0
            good = up == it.get("good_when_up", True)
            cls = "up" if good else "down"
            arrow = icon("up" if up else "down")
            sign = "+" if up else "−"
            val = f"{abs(delta):.1f}".replace(".", ",")
            delta_html = f'<div class="delta {cls}">{arrow}<b>{sign}{val}%</b>&nbsp;{it["vs"]}</div>'
        unit = f"<small>{it['unit']}</small>" if it.get("unit") else ""
        blocks.append(
            f'<div><div class="kpi-label">{it["label"]}</div>'
            f'<div class="kpi-num">{it["value"]}{unit}</div>{delta_html}</div>'
        )
    _html(f'<div class="kpi-stack">{"".join(blocks)}</div>')


# ------------------------------------------------------------ fleet card
def render_fleet(primary: dict, secondary: dict | None, actions: list[tuple], states: list[tuple]) -> None:
    def card(c: dict, ghost: bool) -> str:
        return (
            f'<div class="fleet-card{" ghost" if ghost else ""}">'
            f'<div class="fc-top"><span>{c["label"]}</span><span class="fc-brand">LOGIX</span></div>'
            f'<div class="fc-chip"></div>'
            f'<div class="fc-num">**** **** **** {c["num"]}</div>'
            f'<div class="fc-foot"><span>{escape(c["name"])}</span><span>{c["right"]}</span></div>'
            "</div>"
        )

    qa = "".join(
        f'<a href="{href}" target="_self"><span class="sq">{icon(ic)}</span>{label}</a>'
        for ic, label, href in actions
    )
    faces = "".join(
        f'<div title="{escape(name)}"><span class="face" style="background:{FACE_COLORS[i % len(FACE_COLORS)]}">'
        f"{escape(code)}</span>{escape(code)}</div>"
        for i, (name, code) in enumerate(states)
    )
    _html(
        f"""
        <div class="c-head" id="moda">
            <div><div class="c-title">Moda dominan</div><div class="c-sub">Aksi cepat</div></div>
            <a class="mini-btn" href="#analisis" target="_self">{icon("plus")}Grafik</a>
        </div>
        <div class="wallet">{card(primary, False)}{card(secondary, True) if secondary else ""}</div>
        <div class="qa">{qa}</div>
        <div class="qp-head"><span>State dengan sales tertinggi</span>{icon("dots-v")}</div>
        <div class="qp">{faces}</div>
        """
    )


# ------------------------------------------------------- mid-row cards
def render_limit(title: str, sub: str, done: int, target: int, left: str, right: str) -> None:
    pct = done / target * 100 if target else 0
    _html(
        f"""
        <div class="c-head" id="kiriman">
            <div><div class="c-title">{title}</div><div class="c-sub">{sub}</div></div>
            <span class="edit-ico">{icon("edit")}</span>
        </div>
        <div class="bar-track"><div class="bar-fill" style="width:{pct:.1f}%"></div></div>
        <div class="bar-cap"><span>{left}</span><span>{right}</span></div>
        """
    )


def render_tips(title: str, text: str, link: str) -> None:
    pattern = [
        "n n n g",
        "n n o g",
        "n n g g",
        "gl o g g",
    ]
    blocks = "".join(f'<i class="{c}"></i>' for row in pattern for c in row.split())
    _html(
        f"""
        <div class="tips">
            <div>
                <div class="c-title">{title}</div>
                <div class="tips-text">{text}</div>
                <a class="tips-link" href="{link}" target="_self">Baca selengkapnya {icon("chev-right")}</a>
            </div>
            <div class="blocks" aria-hidden="true">{blocks}</div>
        </div>
        """
    )


# ------------------------------------------------------ bottom-row cards
def render_cost(title: str, sub: str, total: str, parts: list[tuple]) -> None:
    """parts: (label, pct, color)."""
    seg = "".join(
        f'<i style="--c:{color};width:{pct:.2f}%"></i>' for _, pct, color in parts if pct > 0
    )
    rows = "".join(
        f'<div><i style="background:{color}"></i>{escape(label)}<b>{pct:.0f}%</b></div>'
        for label, pct, color in parts
    )
    _html(
        f"""
        <div id="kategori"><div class="c-title">{title}</div><div class="c-sub">{sub}</div></div>
        <div class="big-num md" style="margin-top:26px">{total}</div>
        <div class="seg">{seg}</div>
        <div class="legend-list">{rows}</div>
        """
    )


def _arc(cx: float, cy: float, r: float, a0: float, a1: float) -> str:
    """Busur dari sudut a0 ke a1 (derajat, 180 = kiri, 0 = kanan)."""
    x0, y0 = cx + r * math.cos(math.radians(a0)), cy - r * math.sin(math.radians(a0))
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1))
    return f"M{x0:.2f},{y0:.2f} A{r},{r} 0 0 1 {x1:.2f},{y1:.2f}"


def render_health(title: str, sub: str, value: str, delta: float, vs: str, pct: float, caption: str, note: str) -> None:
    segments, gap, width = 5, 4.0, 40
    span = (180 - gap * (segments - 1)) / segments
    cx, cy, r = 160, 160, 130
    colors = ["#D8E64B", "#C6DF4F", "#AFD450", "#98C94D", "#86BF45"]
    filled_deg = 180 * max(0.0, min(pct, 100)) / 100
    paths = []
    for i in range(segments):
        start = 180 - i * (span + gap)
        end = start - span
        paths.append(
            f'<path d="{_arc(cx, cy, r, start, end)}" stroke="#F1F1F1" stroke-width="{width}" fill="none"/>'
        )
        seg_start_deg = i * (span + gap)
        fill_end = min(filled_deg, seg_start_deg + span)
        if fill_end > seg_start_deg:
            paths.append(
                f'<path d="{_arc(cx, cy, r, start, 180 - fill_end)}" stroke="{colors[i]}" '
                f'stroke-width="{width}" fill="none"/>'
                f'<path d="{_arc(cx, cy, r, start, 180 - fill_end)}" stroke="url(#gh)" '
                f'stroke-width="{width}" fill="none"/>'
            )
    up = delta >= 0
    svg = (
        '<svg viewBox="0 0 320 180" aria-hidden="true"><defs>'
        '<pattern id="gh" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
        '<rect width="2" height="7" fill="rgba(255,255,255,0.35)"/></pattern></defs>'
        + "".join(paths)
        + "</svg>"
    )
    _html(
        f"""
        <div><div class="c-title">{title}</div><div class="c-sub">{sub}</div></div>
        <div class="big-num md" style="margin-top:26px">{value}</div>
        <div class="delta {"up" if up else "down"}" style="margin-top:4px">{icon("up" if up else "down")}<b>{"+" if up else "−"}{f"{abs(delta):.1f}".replace(".", ",")}%</b>&nbsp;{vs}</div>
        <div class="gauge">{svg}<div class="gauge-val">{pct:.0f}%</div></div><div class="gauge-cap">{caption}</div>
        <div class="foot-note">{note}</div>
        """
    )


def render_goals(title: str, groups: list[tuple[str, list[dict]]]) -> None:
    """groups: (judul grup, [dict(mode, done, total, target_txt, cap, color)])."""
    body = []
    for group, rows in groups:
        body.append(f'<div class="goal-group">{group}</div>')
        for row in rows:
            pct = row["done"] / row["total"] * 100 if row["total"] else 0
            body.append(
                f'<div class="goal"><span class="thumb">{icon(MODE_ICON.get(row["mode"], "package"))}</span>'
                f'<div class="goal-body"><div class="goal-top"><span>{escape(row["mode"])}</span>'
                f'<span>{row["done_txt"]} <em>/ {row["total_txt"]}</em></span></div>'
                f'<div class="bar-track"><div class="bar-fill {row["color"]}" style="width:{pct:.1f}%"></div></div>'
                f'<div class="goal-cap">{row["cap"]}</div></div></div>'
            )
    _html(f'<div class="c-title">{title}</div>{"".join(body)}')


def render_transactions(rows: list[dict]) -> None:
    """rows: dict(category, name, date, amount, ok, status)."""
    items = []
    for r in rows:
        ic, color = CATEGORY_LOGO.get(r["category"], ("package", "#6E6E6E"))
        items.append(
            f'<div class="tx"><span class="logo" style="background:{color}">{icon(ic)}</span>'
            f'<div class="tx-body"><div class="tx-name" title="{escape(r["name"])}">{escape(r["name"])}</div>'
            f'<div class="tx-date">{r["date"]}</div></div>'
            f'<div class="tx-amt"><div>{r["amount"]}</div>'
            f'<div class="{"ok" if r["ok"] else "bad"}">{r["status"]}</div></div></div>'
        )
    _html(
        f'<div class="tx-head"><span>{icon("sort").replace("<svg", "<svg style=width:14px;height:14px", 1)} Produk</span>'
        f'<span>Profit</span></div>{"".join(items)}'
    )


def render_card_title(title: str, sub: str = "", anchor: str = "") -> None:
    anchor_attr = f' id="{anchor}"' if anchor else ""
    sub_html = f'<div class="c-sub">{sub}</div>' if sub else ""
    _html(f'<div{anchor_attr}><div class="c-title">{title}</div>{sub_html}</div>')


# ------------------------------------------------------------ analysis
def render_section_head(title: str, sub: str, anchor: str) -> None:
    _html(
        f'<div class="sec-head" id="{anchor}"><div class="sec-title">{title}</div>'
        f'<div class="sec-sub">{sub}</div></div>'
    )


def render_card_head(index: str, eyebrow: str, title: str, meta: str, anchor: str = "") -> None:
    anchor_attr = f' id="{anchor}"' if anchor else ""
    _html(
        f"""
        <div class="card-head"{anchor_attr}>
            <div class="card-eyebrow"><span class="idx">{index}</span><span>{eyebrow}</span></div>
            <div class="card-title">{title}</div>
            <div class="card-meta">{meta}</div>
        </div>
        """
    )


def render_insight(text: str, label: str = "Baca") -> None:
    _html(
        f'<div class="insight"><span class="insight-label">{label}</span>'
        f'<span class="insight-text">{text}</span></div>'
    )


def render_footer(total_rows: str) -> None:
    _html(
        '<div class="footer-note" id="sumber">'
        f"Sumber data: <b>Sample Superstore</b> (Kaggle) &middot; {total_rows} baris &middot; "
        "dibaca langsung dari <b>Supabase (PostgreSQL)</b> &middot; "
        "Dibangun dengan Streamlit &amp; Plotly &mdash; semua angka mengikuti filter aktif."
        "</div>"
    )
