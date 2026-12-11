import streamlit as st

from charts import (
    build_box,
    build_heatmap,
    build_map,
    build_scatter,
    build_trend,
    build_treemap,
)
from db import load_shipments_data
from formatting import fmt_dec, fmt_int, fmt_pct, fmt_usd, fmt_usd_compact
from theme import PLOTLY_CONFIG, apply_custom_theme
from ui import (
    render_card_head,
    render_finding,
    render_footer,
    render_insight,
    render_kpi_stack,
    render_page_head,
    render_section_head,
    render_side_meta,
    render_sidebar,
)

st.set_page_config(
    page_title="Superstore · Logistics Intelligence",
    page_icon="🚚",
    layout="wide",
    initial_sidebar_state="collapsed",
)

apply_custom_theme()

try:
    df = load_shipments_data()
except Exception as exc:
    st.error(f"Gagal terhubung ke Supabase: {exc}")
    st.stop()

if df.empty:
    st.warning("Tabel `logistics_shipments` kosong.")
    st.stop()

# ----------------------------------------------------------------- filters
# Widget filter berada di popover pada kepala halaman. Nilainya dibaca dari
# session_state lebih dulu agar seluruh halaman memakai filter yang sama.
ss = st.session_state
years_available = sorted(df["order_year"].unique().tolist())
regions_available = sorted(df["region"].unique().tolist())
categories_available = sorted(df["category"].unique().tolist())

ss.setdefault("f_years", years_available)
ss.setdefault("f_regions", regions_available)
ss.setdefault("f_states", [])
ss.setdefault("f_cities", [])
ss.setdefault("f_categories", categories_available)
# Tulis ulang setiap run: Streamlit menghapus state widget yang tidak tampil
# pada sebuah run (misalnya isi popover yang tertutup), sehingga pilihan
# filter akan hilang tanpa langkah ini.
for _key in ("f_years", "f_regions", "f_states", "f_cities", "f_categories"):
    ss[_key] = ss[_key]

states_pool = df[df["region"].isin(ss.f_regions)] if ss.f_regions else df
states_available = sorted(states_pool["state"].unique().tolist())
ss.f_states = [s for s in ss.f_states if s in states_available]
cities_pool = states_pool[states_pool["state"].isin(ss.f_states)] if ss.f_states else states_pool
cities_available = sorted(cities_pool["city"].unique().tolist())
ss.f_cities = [c for c in ss.f_cities if c in cities_available]

filtered = df
if ss.f_years:
    filtered = filtered[filtered["order_year"].isin(ss.f_years)]
if ss.f_regions:
    filtered = filtered[filtered["region"].isin(ss.f_regions)]
if ss.f_states:
    filtered = filtered[filtered["state"].isin(ss.f_states)]
if ss.f_cities:
    filtered = filtered[filtered["city"].isin(ss.f_cities)]
if ss.f_categories:
    filtered = filtered[filtered["category"].isin(ss.f_categories)]

years_sel = sorted(ss.f_years) or years_available
if len(years_sel) == 1:
    period = f"{years_sel[0]}"
elif years_sel == list(range(years_sel[0], years_sel[-1] + 1)):
    period = f"{years_sel[0]}–{years_sel[-1]}"
else:
    period = f"{len(years_sel)} tahun"
n_active = sum(
    [
        bool(ss.f_regions) and len(ss.f_regions) < len(regions_available),
        bool(ss.f_states),
        bool(ss.f_cities),
        bool(ss.f_categories) and len(ss.f_categories) < len(categories_available),
    ]
)
full_period = f"{years_available[0]}–{years_available[-1]}"

# -------------------------------------------------------------------- shell
with st.container(key="shell"):
    col_side, col_main = st.columns([1, 4.75])

with col_side:
    with st.container(key="side"):
        render_sidebar()
        render_side_meta(fmt_int(len(df)), fmt_int(len(filtered)), full_period)

main = col_main.container(key="main")

with main:
    with st.container(key="topbar"):
        c_head, c_year, c_filter = st.columns([3.6, 0.95, 0.85], vertical_alignment="center")
        with c_head:
            render_page_head(
                fmt_int(len(df)),
                full_period,
                int(df["region"].nunique()),
                int(df["category"].nunique()),
            )
        with c_year:
            with st.popover(period, icon=":material/calendar_month:", key="pop-year"):
                st.markdown('<div class="pop-title">Periode</div>', unsafe_allow_html=True)
                st.multiselect("Tahun (Order Year)", options=years_available, key="f_years", placeholder="Pilih tahun")
        with c_filter:
            with st.popover(f"Filter · {n_active}" if n_active else "Filter", icon=":material/tune:", key="pop-filter"):
                st.markdown('<div class="pop-title">Geografi</div>', unsafe_allow_html=True)
                st.multiselect("Region", options=regions_available, key="f_regions", placeholder="Pilih region")
                st.multiselect(
                    "State",
                    options=states_available,
                    key="f_states",
                    placeholder="Semua state",
                    help="Kosongkan untuk menampilkan seluruh state pada region terpilih.",
                )
                st.multiselect(
                    "City",
                    options=cities_available,
                    key="f_cities",
                    placeholder="Semua city",
                    help="Kosongkan untuk menampilkan seluruh city pada cakupan terpilih.",
                )
                st.markdown('<div class="pop-title">Produk</div>', unsafe_allow_html=True)
                st.multiselect("Category", options=categories_available, key="f_categories", placeholder="Pilih kategori")
                st.caption(f"{fmt_int(len(filtered))} dari {fmt_int(len(df))} baris terpilih.")

if filtered.empty:
    with main:
        st.info(
            "Tidak ada data pengiriman yang cocok dengan kombinasi filter saat ini. "
            "Longgarkan salah satu filter melalui tombol Filter."
        )
    st.stop()

# ------------------------------------------------------------------ metrics
n_rows = len(filtered)
avg_lead = float(filtered["lead_time_days"].mean())
median_lead = float(filtered["lead_time_days"].median())
total_sales = float(filtered["sales"].sum())
total_profit = float(filtered["profit"].sum())
margin_pct = (total_profit / total_sales * 100) if total_sales else 0.0
loss_pct = float((filtered["profit"] < 0).mean() * 100)
top_mode = filtered["ship_mode"].value_counts().index[0]
top_mode_share = float(filtered["ship_mode"].value_counts(normalize=True).iloc[0] * 100)

region_means = filtered.groupby("region")["lead_time_days"].mean().sort_values(ascending=False)
high_discount = filtered[filtered["discount"] >= 0.4]
high_discount_loss = float((high_discount["profit"] < 0).mean() * 100) if len(high_discount) else 0.0
if len(region_means) >= 2:
    region_note = (
        f"{region_means.index[0]} wilayah paling lambat, selisih hanya "
        f"{fmt_dec(region_means.max() - region_means.min(), 2)} hari."
    )
else:
    region_note = f"Wilayah terpilih: {region_means.index[0]}."

with main:
    # ------------------------------------------------ tren + KPI (kartu utama)
    with st.container(key="row-top"):
        col_trend, col_kpi = st.columns([2.3, 1], gap="medium")
        with col_trend:
            with st.container(key="card-trend"):
                spec = build_trend(filtered)
                render_card_head("01", "Dinamika waktu", spec.title, spec.meta, anchor="tren")
                st.plotly_chart(spec.fig, width="stretch", theme=None, config=PLOTLY_CONFIG)
                render_insight(spec.insight)
        with col_kpi:
            with st.container(key="card-kpi"):
                render_kpi_stack(
                    [
                        dict(
                            label="Lead time",
                            value=fmt_dec(avg_lead, 2),
                            unit="hari",
                            foot=f"Median {fmt_dec(median_lead, 0)} hari &middot; {fmt_pct(top_mode_share, 0)} {top_mode}",
                        ),
                        dict(
                            label="Pengiriman",
                            value=fmt_int(n_rows),
                            foot=f"{filtered['order_year'].nunique()} tahun &middot; "
                            f"{filtered['region'].nunique()} region &middot; "
                            f"{filtered['category'].nunique()} kategori",
                        ),
                        dict(
                            label="Sales",
                            value=fmt_usd(total_sales),
                            foot=f"Rata-rata {fmt_usd(total_sales / n_rows)} per kiriman",
                        ),
                        dict(
                            label="Profit",
                            value=fmt_usd(total_profit),
                            foot=f"Margin {fmt_pct(margin_pct, 1)} &middot; {fmt_pct(loss_pct, 1)} transaksi rugi",
                        ),
                    ]
                )

    # ------------------------------------------------------- temuan utama
    with st.container(key="row-find"):
        f_lead, f_profit, f_disc = st.columns(3, gap="medium")
        with f_lead:
            with st.container(key="card-find-lead"):
                render_finding("Lead time", f"{fmt_dec(avg_lead, 2)} hari", region_note)
        with f_profit:
            with st.container(key="card-find-profit"):
                render_finding(
                    "Kualitas profit",
                    f"{fmt_pct(loss_pct, 1)} transaksi rugi",
                    f"Margin {fmt_pct(margin_pct, 1)} dari {fmt_usd_compact(total_sales)} sales.",
                    bar_pct=loss_pct,
                    tone="orange",
                )
        with f_disc:
            with st.container(key="card-find-discount"):
                enough = len(high_discount) >= 20
                render_finding(
                    "Diskon tinggi",
                    f"{fmt_pct(high_discount_loss, 1)} merugi" if enough else "Sampel diskon terbatas",
                    (
                        f"Dari {fmt_int(len(high_discount))} transaksi berdiskon ≥40%."
                        if len(high_discount)
                        else "Tidak ada transaksi diskon ≥40% pada filter ini."
                    ),
                    bar_pct=high_discount_loss if enough else None,
                    tone="orange",
                )

    # ------------------------------------------------------------ analisis
    render_section_head(
        "Analisis mendalam",
        "Waktu → wilayah → produk → profitabilitas. Semua judul dihitung dari data yang sedang difilter.",
        anchor="analisis",
    )

    with st.container(key="row-map"):
        col_map, col_heat = st.columns([1.12, 1], gap="medium")
        with col_map:
            with st.container(key="card-map"):
                spec = build_map(filtered)
                render_card_head("02", "Sebaran wilayah", spec.title, spec.meta, anchor="peta")
                st.plotly_chart(spec.fig, width="stretch", theme=None, config=PLOTLY_CONFIG)
                render_insight(spec.insight)
        with col_heat:
            with st.container(key="card-heatmap"):
                spec = build_heatmap(filtered)
                render_card_head("03", "Kategori × moda", spec.title, spec.meta, anchor="heatmap")
                st.plotly_chart(spec.fig, width="stretch", theme=None, config=PLOTLY_CONFIG)
                render_insight(spec.insight)

    with st.container(key="row-split"):
        col_box, col_tree = st.columns(2, gap="medium")
        with col_box:
            with st.container(key="card-box"):
                spec = build_box(filtered)
                render_card_head("04", "Sebaran lead time", spec.title, spec.meta, anchor="sebaran")
                st.plotly_chart(spec.fig, width="stretch", theme=None, config=PLOTLY_CONFIG)
                render_insight(spec.insight)
        with col_tree:
            with st.container(key="card-treemap"):
                spec = build_treemap(filtered)
                render_card_head("05", "Hierarki nilai", spec.title, spec.meta, anchor="treemap")
                st.plotly_chart(spec.fig, width="stretch", theme=None, config=PLOTLY_CONFIG)
                render_insight(spec.insight)

    with st.container(key="card-scatter"):
        spec = build_scatter(filtered)
        render_card_head("06", "Nilai vs profit", spec.title, spec.meta, anchor="profit")
        st.plotly_chart(spec.fig, width="stretch", theme=None, config=PLOTLY_CONFIG)
        render_insight(spec.insight)

    render_footer(fmt_int(len(df)))
