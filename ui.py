"""Komponen HTML kustom untuk hero, KPI, kartu grafik, dan sidebar."""

import streamlit as st

from formatting import fmt_int

_ICONS = {
    "clock": """
        <svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"
             stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <circle cx="8" cy="8" r="5.6"/>
            <path d="M8 4.9V8l2.1 1.35"/>
        </svg>
    """,
    "package": """
        <svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"
             stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M8 1.8 13.2 4.5v7L8 14.2 2.8 11.5v-7L8 1.8Z"/>
            <path d="M2.8 4.5 8 7.2l5.2-2.7"/>
            <path d="M8 7.2v7"/>
        </svg>
    """,
    "dollar": """
        <svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"
             stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M8 1.8v12.4"/>
            <path d="M11.1 4.9c-.55-.75-1.7-1.2-3-1.2-1.7 0-3 .85-3 2.05 0 1.25 1.4 1.9 3 2.1
                     1.6.2 3 .85 3 2.1 0 1.2-1.3 2.05-3 2.05-1.3 0-2.45-.45-3-1.2"/>
        </svg>
    """,
    "trend": """
        <svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"
             stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M2 11.2 6.1 7.1l2.5 2.5L14 4.2"/>
            <path d="M10.4 4.2H14v3.6"/>
        </svg>
    """,
}


def render_hero(
    total_rows: int,
    year_min: int,
    year_max: int,
    n_regions: int,
    n_categories: int,
) -> None:
    st.markdown(
        f"""
        <section class="hero">
            <span class="hero-eyebrow">Superstore &middot; Logistics Intelligence</span>
            <h1>Dari pesanan ke pengiriman,<br>dalam satu pandangan.</h1>
            <p class="hero-sub">
                Menelusuri <b>{fmt_int(total_rows)}</b> transaksi Superstore <b>{year_min}&ndash;{year_max}</b>
                untuk memetakan kecepatan kirim, sebaran wilayah, dan kualitas profit
                &mdash; dalam satu alur baca.
            </p>
            <div class="hero-meta">
                <span class="meta-item"><b>{fmt_int(total_rows)}</b> kiriman</span>
                <span class="meta-item"><b>{year_min}&ndash;{year_max}</b> periode</span>
                <span class="meta-item"><b>{n_regions}</b> region</span>
                <span class="meta-item"><b>{n_categories}</b> kategori</span>
            </div>
        </section>
        """,
        unsafe_allow_html=True,
    )


def render_kpi(icon: str, label: str, value: str, foot: str) -> None:
    st.markdown(
        f"""
        <div class="kpi-reveal">
            <div class="kpi-card">
                <div class="kpi-top">
                    <span class="kpi-label">{label}</span>
                    <span class="kpi-icon">{_ICONS[icon]}</span>
                </div>
                <div class="kpi-value">{value}</div>
                <div class="kpi-foot">{foot}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_read_strip(items: list[dict[str, str]]) -> None:
    cells = "".join(
        (
            '<div class="read-item">'
            f'<div class="read-label">{item["label"]}</div>'
            f'<span class="read-value">{item["value"]}</span>'
            f'<span class="read-note">{item["note"]}</span>'
            "</div>"
        )
        for item in items
    )
    st.markdown(f'<div class="read-strip">{cells}</div>', unsafe_allow_html=True)


def render_section_head(kicker: str, title: str, note: str = "") -> None:
    st.markdown(
        f"""
        <div class="section-head">
            <div>
                <div class="section-kicker">{kicker}</div>
                <div class="section-title">{title}</div>
            </div>
            <div class="section-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_card_head(index: str, eyebrow: str, title: str, meta: str) -> None:
    st.markdown(
        f"""
        <div class="card-head">
            <div class="card-eyebrow"><span class="idx">{index}</span><span>{eyebrow}</span></div>
            <div class="card-title">{title}</div>
            <div class="card-meta">{meta}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_insight(text: str, label: str = "Baca") -> None:
    st.markdown(
        f'<div class="insight"><span class="insight-label">{label}</span>'
        f'<span class="insight-text">{text}</span></div>',
        unsafe_allow_html=True,
    )


def render_sidebar_header() -> None:
    st.sidebar.markdown(
        """
        <div class="side-head">
            <span class="side-mark">S</span>
            <div>
                <div class="side-title">Filter Data</div>
                <div class="side-sub">Superstore &middot; Logistics Intelligence</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_filter_label(text: str) -> None:
    st.sidebar.markdown(f'<div class="filter-label">{text}</div>', unsafe_allow_html=True)


def render_sidebar_meta(
    total_rows: int,
    filtered_rows: int,
    year_min: int,
    year_max: int,
) -> None:
    st.sidebar.markdown(
        f"""
        <div class="side-meta">
            <div class="side-meta-title">Cakupan data</div>
            <div class="side-meta-row"><span>Baris terpilih</span><b>{fmt_int(filtered_rows)} / {fmt_int(total_rows)}</b></div>
            <div class="side-meta-row"><span>Periode</span><b>{year_min}&ndash;{year_max}</b></div>
            <div class="side-meta-row"><span>Sumber</span><b>Supabase</b></div>
            <div class="side-meta-row"><span>Dataset</span><b>Superstore</b></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_footer(total_rows: int) -> None:
    st.markdown(
        (
            '<div class="footer-note">'
            f"Sumber data: <b>Sample Superstore</b> (Kaggle) &middot; {fmt_int(total_rows)} baris &middot; "
            "dibaca langsung dari <b>Supabase (PostgreSQL)</b><br>"
            "Dibangun dengan Streamlit &amp; Plotly &mdash; semua angka mengikuti filter aktif."
            "</div>"
        ),
        unsafe_allow_html=True,
    )
