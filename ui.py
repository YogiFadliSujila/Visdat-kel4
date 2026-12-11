"""Komponen HTML bergaya "Ledger": sidebar, kepala halaman, KPI, temuan, dan kartu grafik.

Hanya menampilkan data yang memang ada di dataset: tidak ada elemen dekoratif
yang berpura-pura berisi data.
"""

from __future__ import annotations

import streamlit as st

_SVG = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{}</svg>'
)

_PATHS = {
    "grid": '<rect x="4" y="4" width="6.5" height="6.5" rx="1.6"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.6"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.6"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.6"/>',
    "trend": '<rect x="4" y="5" width="16" height="13" rx="2"/><path d="m7.5 14 3-3 2.5 2 3.5-4"/>',
    "map": '<path d="M9 4.5 3.5 6.5v13L9 17.5l6 2 5.5-2v-13L15 6.5z"/><path d="M9 4.5v13M15 6.5v13"/>',
    "heat": '<rect x="4" y="4" width="16" height="16" rx="2.5"/><path d="M4 9.5h16M4 14.5h16M9.5 4v16M14.5 4v16"/>',
    "box": '<rect x="5" y="8" width="5" height="8" rx="1"/><rect x="14" y="6" width="5" height="10" rx="1"/><path d="M7.5 4v4M7.5 16v4M16.5 3v3M16.5 16v4"/>',
    "tree": '<rect x="4" y="4" width="16" height="16" rx="2.5"/><path d="M12 4v16M12 11h8"/>',
    "scatter": '<path d="M4 4v16h16"/><circle cx="9" cy="14" r="1.3"/><circle cx="12.5" cy="10" r="1.3"/><circle cx="16" cy="12.5" r="1.3"/><circle cx="17.5" cy="7" r="1.3"/>',
}


def icon(name: str) -> str:
    return _SVG.format(_PATHS[name])


def _html(markup: str) -> None:
    st.markdown(markup, unsafe_allow_html=True)


# ----------------------------------------------------------------- sidebar
def render_sidebar() -> None:
    items = [
        ("grid", "Ringkasan", "#ringkasan", True),
        ("trend", "Dinamika waktu", "#tren", False),
        ("map", "Sebaran wilayah", "#peta", False),
        ("heat", "Kategori × moda", "#heatmap", False),
        ("box", "Sebaran lead time", "#sebaran", False),
        ("tree", "Hierarki nilai", "#treemap", False),
        ("scatter", "Nilai vs profit", "#profit", False),
    ]
    links = "".join(
        f'<a class="nav-item{" active" if active else ""}" href="{href}" target="_self">{icon(ic)}{label}</a>'
        for ic, label, href, active in items
    )
    _html(f'<div class="brand">LOGIX<i></i></div><nav class="nav" aria-label="Navigasi">{links}</nav>')


def render_side_meta(total_rows: str, filtered_rows: str, period: str) -> None:
    _html(
        f"""
        <div class="side-meta">
            <div class="side-meta-title">Cakupan data</div>
            <div class="side-meta-row"><span>Baris terpilih</span><b>{filtered_rows} / {total_rows}</b></div>
            <div class="side-meta-row"><span>Periode</span><b>{period}</b></div>
            <div class="side-meta-row"><span>Sumber</span><b>Supabase</b></div>
            <div class="side-meta-row"><span>Dataset</span><b>Superstore</b></div>
        </div>
        """
    )


# --------------------------------------------------------------- page head
def render_page_head(total_rows: str, period: str, n_regions: int, n_categories: int) -> None:
    _html(
        f"""
        <div class="page-head" id="ringkasan">
            <div class="page-title">Dashboard Intelijen Logistik</div>
            <div class="page-sub">
                Menelusuri <b>{total_rows}</b> transaksi Superstore <b>{period}</b> &middot;
                {n_regions} region &middot; {n_categories} kategori &mdash; kecepatan kirim,
                sebaran wilayah, dan kualitas profit dalam satu alur baca.
            </div>
        </div>
        """
    )


# --------------------------------------------------------------------- KPI
def render_kpi_stack(items: list[dict]) -> None:
    """items: dict(label, value, foot, unit opsional)."""
    blocks = []
    for it in items:
        unit = f"<small>{it['unit']}</small>" if it.get("unit") else ""
        blocks.append(
            f'<div class="kpi"><div class="kpi-label">{it["label"]}</div>'
            f'<div class="kpi-num">{it["value"]}{unit}</div>'
            f'<div class="kpi-foot">{it["foot"]}</div></div>'
        )
    _html(f'<div class="kpi-stack">{"".join(blocks)}</div>')


# ---------------------------------------------------------------- findings
def render_finding(label: str, value: str, note: str, bar_pct: float | None = None, tone: str = "") -> None:
    """Satu temuan utama. bar_pct hanya diisi bila nilainya memang proporsi dari data."""
    bar = ""
    if bar_pct is not None:
        width = max(0.0, min(bar_pct, 100.0))
        bar = f'<div class="bar-track"><div class="bar-fill {tone}" style="width:{width:.1f}%"></div></div>'
    _html(
        f'<div class="c-sub">{label}</div>'
        f'<div class="find-value">{value}</div>{bar}'
        f'<div class="find-note">{note}</div>'
    )


# ------------------------------------------------------------ chart cards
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
        '<div class="footer-note">'
        f"Sumber data: <b>Sample Superstore</b> (Kaggle) &middot; {total_rows} baris &middot; "
        "dibaca langsung dari <b>Supabase (PostgreSQL)</b> &middot; "
        "Dibangun dengan Streamlit &amp; Plotly &mdash; semua angka mengikuti filter aktif."
        "</div>"
    )
