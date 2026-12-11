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
    render_footer,
    render_filter_label,
    render_hero,
    render_insight,
    render_kpi,
    render_read_strip,
    render_section_head,
    render_sidebar_header,
    render_sidebar_meta,
)

st.set_page_config(
    page_title="Superstore · Logistics Intelligence",
    page_icon="🚚",
    layout="wide",
    initial_sidebar_state="auto",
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

# ------------------------------------------------------------------ sidebar
render_sidebar_header()

render_filter_label("Periode")
years_available = sorted(df["order_year"].unique().tolist())
selected_years = st.sidebar.multiselect(
    "Tahun (Order Year)",
    options=years_available,
    default=years_available,
    placeholder="Pilih tahun",
)

render_filter_label("Geografi")
regions_available = sorted(df["region"].unique().tolist())
selected_regions = st.sidebar.multiselect(
    "Region",
    options=regions_available,
    default=regions_available,
    placeholder="Pilih region",
)

states_pool = df[df["region"].isin(selected_regions)] if selected_regions else df
states_available = sorted(states_pool["state"].unique().tolist())
selected_states = st.sidebar.multiselect(
    "State",
    options=states_available,
    default=[],
    placeholder="Semua state",
    help="Kosongkan untuk menampilkan seluruh state pada region terpilih.",
)

cities_pool = (
    states_pool[states_pool["state"].isin(selected_states)]
    if selected_states
    else states_pool
)
cities_available = sorted(cities_pool["city"].unique().tolist())
selected_cities = st.sidebar.multiselect(
    "City",
    options=cities_available,
    default=[],
    placeholder="Semua city",
    help="Kosongkan untuk menampilkan seluruh city pada cakupan terpilih.",
)

render_filter_label("Produk")
categories_available = sorted(df["category"].unique().tolist())
selected_categories = st.sidebar.multiselect(
    "Category",
    options=categories_available,
    default=categories_available,
    placeholder="Pilih kategori",
)

filtered = df.copy()
if selected_years:
    filtered = filtered[filtered["order_year"].isin(selected_years)]
if selected_regions:
    filtered = filtered[filtered["region"].isin(selected_regions)]
if selected_states:
    filtered = filtered[filtered["state"].isin(selected_states)]
if selected_cities:
    filtered = filtered[filtered["city"].isin(selected_cities)]
if selected_categories:
    filtered = filtered[filtered["category"].isin(selected_categories)]

render_sidebar_meta(
    total_rows=len(df),
    filtered_rows=len(filtered),
    year_min=int(df["order_year"].min()),
    year_max=int(df["order_year"].max()),
)

# --------------------------------------------------------------------- hero
render_hero(
    total_rows=len(df),
    year_min=int(df["order_year"].min()),
    year_max=int(df["order_year"].max()),
    n_regions=int(df["region"].nunique()),
    n_categories=int(df["category"].nunique()),
)

if filtered.empty:
    st.info(
        "Tidak ada data pengiriman yang cocok dengan kombinasi filter saat ini. "
        "Longgarkan salah satu filter di sidebar."
    )
    st.stop()

# ---------------------------------------------------------------------- kpi
n_rows = len(filtered)
avg_lead = float(filtered["lead_time_days"].mean())
median_lead = float(filtered["lead_time_days"].median())
total_sales = float(filtered["sales"].sum())
total_profit = float(filtered["profit"].sum())
margin_pct = (total_profit / total_sales * 100) if total_sales else 0.0
loss_pct = float((filtered["profit"] < 0).mean() * 100)
top_mode = filtered["ship_mode"].value_counts().index[0]
top_mode_share = float(filtered["ship_mode"].value_counts(normalize=True).iloc[0] * 100)

with st.container(key="row-kpi"):
    k1, k2, k3, k4 = st.columns(4, gap="medium")
    with k1:
        render_kpi(
            "clock",
            "Lead Time",
            f'{fmt_dec(avg_lead, 2)}<span class="kpi-unit">hari</span>',
            f"Median {fmt_dec(median_lead, 0)} hari &middot; "
            f"{fmt_pct(top_mode_share, 0)} {top_mode}",
        )
    with k2:
        render_kpi(
            "package",
            "Pengiriman",
            fmt_int(n_rows),
            f"{filtered['order_year'].nunique()} tahun &middot; "
            f"{filtered['region'].nunique()} region &middot; "
            f"{filtered['category'].nunique()} kategori",
        )
    with k3:
        render_kpi(
            "dollar",
            "Sales",
            fmt_usd(total_sales),
            f"Rata-rata {fmt_usd(total_sales / n_rows)} per kiriman",
        )
    with k4:
        render_kpi(
            "trend",
            "Profit",
            fmt_usd(total_profit),
            f"Margin {fmt_pct(margin_pct, 1)} &middot; "
            f"{fmt_pct(loss_pct, 1)} transaksi rugi",
        )

# ------------------------------------------------------------ executive read
region_means = filtered.groupby("region")["lead_time_days"].mean().sort_values(ascending=False)
top_region = region_means.index[0]
top_region_val = float(region_means.iloc[0])
high_discount = filtered[filtered["discount"] >= 0.4]
high_discount_loss = (
    float((high_discount["profit"] < 0).mean() * 100) if len(high_discount) else 0.0
)

if len(region_means) >= 2:
    region_note = (
        f"{top_region} wilayah paling lambat, selisih hanya "
        f"{fmt_dec(region_means.max() - region_means.min(), 2)} hari."
    )
else:
    region_note = f"Wilayah terpilih: {top_region}."

read_items = [
    {
        "label": "Lead time",
        "value": f"{fmt_dec(avg_lead, 2)} hari",
        "note": region_note,
    },
    {
        "label": "Kualitas profit",
        "value": f"{fmt_pct(loss_pct, 1)} transaksi rugi",
        "note": f"Margin {fmt_pct(margin_pct, 1)} dari {fmt_usd_compact(total_sales)} sales.",
    },
    {
        "label": "Diskon tinggi",
        "value": (
            f"{fmt_pct(high_discount_loss, 1)} merugi"
            if len(high_discount) >= 20
            else "Sampel diskon terbatas"
        ),
        "note": (
            f"Dari {fmt_int(len(high_discount))} transaksi berdiskon ≥40%."
            if len(high_discount)
            else "Tidak ada transaksi diskon ≥40% pada filter ini."
        ),
    },
]
render_read_strip(read_items)

# ------------------------------------------------------------------- charts
render_section_head(
    kicker="Eksplorasi visual",
    title="Enam tampilan, satu alur baca",
    note=(
        "Waktu → wilayah → produk → profitabilitas. "
        "Semua judul dihitung dari data yang sedang difilter."
    ),
)

with st.container(key="chart-trend"):
    spec = build_trend(filtered)
    render_card_head("01", "Dinamika waktu", spec.title, spec.meta)
    st.plotly_chart(spec.fig, width="stretch", theme=None, config=PLOTLY_CONFIG)
    render_insight(spec.insight)

with st.container(key="row-map"):
    col_map, col_heat = st.columns([1.12, 1], gap="medium")
    with col_map:
        with st.container(key="chart-map"):
            spec = build_map(filtered)
            render_card_head("02", "Sebaran wilayah", spec.title, spec.meta)
            st.plotly_chart(spec.fig, width="stretch", theme=None, config=PLOTLY_CONFIG)
            render_insight(spec.insight)
    with col_heat:
        with st.container(key="chart-heatmap"):
            spec = build_heatmap(filtered)
            render_card_head("03", "Kategori × moda", spec.title, spec.meta)
            st.plotly_chart(spec.fig, width="stretch", theme=None, config=PLOTLY_CONFIG)
            render_insight(spec.insight)

with st.container(key="row-split"):
    col_box, col_tree = st.columns(2, gap="medium")
    with col_box:
        with st.container(key="chart-box"):
            spec = build_box(filtered)
            render_card_head("04", "Sebaran lead time", spec.title, spec.meta)
            st.plotly_chart(spec.fig, width="stretch", theme=None, config=PLOTLY_CONFIG)
            render_insight(spec.insight)
    with col_tree:
        with st.container(key="chart-treemap"):
            spec = build_treemap(filtered)
            render_card_head("05", "Hierarki nilai", spec.title, spec.meta)
            st.plotly_chart(spec.fig, width="stretch", theme=None, config=PLOTLY_CONFIG)
            render_insight(spec.insight)

with st.container(key="chart-scatter"):
    spec = build_scatter(filtered)
    render_card_head("06", "Nilai vs profit", spec.title, spec.meta)
    st.plotly_chart(spec.fig, width="stretch", theme=None, config=PLOTLY_CONFIG)
    render_insight(spec.insight)

render_footer(len(df))
