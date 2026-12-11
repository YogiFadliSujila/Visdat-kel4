import pandas as pd
import streamlit as st

from charts import (
    STATE_ABBREV,
    build_box,
    build_heatmap,
    build_map,
    build_scatter,
    build_trend,
    build_treemap,
    build_weekday_balance,
)
from db import load_shipments_data
from formatting import fmt_dec, fmt_int, fmt_pct, fmt_usd, fmt_usd_compact
from theme import PLOTLY_CONFIG, apply_custom_theme
from ui import (
    render_balance_head,
    render_balance_tools,
    render_card_head,
    render_card_title,
    render_cost,
    render_fleet,
    render_footer,
    render_goals,
    render_health,
    render_insight,
    render_kpi_stack,
    render_limit,
    render_section_head,
    render_side_cta,
    render_side_foot,
    render_sidebar,
    render_tips,
    render_top_icons,
    render_transactions,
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
# Widget filter tersebar di top bar (pencarian, popover Filter) dan kartu
# grafik (popover tahun). Nilainya dibaca dari session_state lebih dulu agar
# seluruh halaman memakai filter yang sama dalam satu kali jalan.
ss = st.session_state
years_available = sorted(df["order_year"].unique().tolist())
regions_available = sorted(df["region"].unique().tolist())
categories_available = sorted(df["category"].unique().tolist())

ss.setdefault("f_years", years_available)
ss.setdefault("f_regions", regions_available)
ss.setdefault("f_states", [])
ss.setdefault("f_cities", [])
ss.setdefault("f_categories", categories_available)
ss.setdefault("search", "")
# Tulis ulang setiap run: Streamlit menghapus state widget yang tidak tampil
# pada sebuah run (misalnya isi popover yang tertutup), sehingga pilihan
# filter akan hilang tanpa langkah ini.
for _key in ("f_years", "f_regions", "f_states", "f_cities", "f_categories", "search"):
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
query = ss.search.strip()
if query:
    mask = (
        filtered["city"].str.contains(query, case=False, regex=False)
        | filtered["state"].str.contains(query, case=False, regex=False)
        | filtered["product_name"].str.contains(query, case=False, regex=False)
    )
    filtered = filtered[mask]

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

MONTHS_ID = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]


def yoy(frame: pd.DataFrame, col: str, how: str = "sum") -> tuple[float | None, str]:
    """Perubahan tahun terakhir vs tahun sebelumnya pada data terfilter."""
    years = sorted(frame["order_year"].unique())
    if len(years) < 2:
        return None, ""
    last, prev = years[-1], years[-2]
    grouped = frame.groupby("order_year")[col].agg(how)
    if not grouped.get(prev):
        return None, ""
    return (grouped[last] / grouped[prev] - 1) * 100, f"{last} vs {prev}"


def render_filters() -> None:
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


# -------------------------------------------------------------------- shell
with st.container(key="shell"):
    col_side, col_main = st.columns([1, 4.75])

with col_side:
    with st.container(key="side"):
        render_sidebar(int(filtered["state"].nunique()))
        with st.container(key="side-cta"):
            render_side_cta(fmt_int(len(filtered)))
            st.download_button(
                "Unduh CSV",
                data=filtered.to_csv(index=False).encode("utf-8"),
                file_name="logistics_shipments_filtered.csv",
                mime="text/csv",
                on_click="ignore",
                key="dl-data",
                width="stretch",
            )
        render_side_foot()

main = col_main.container(key="main")

with main:
    with st.container(key="topbar"):
        c_search, c_icons, c_filter = st.columns([2.5, 2.35, 0.78], vertical_alignment="center")
        with c_search:
            st.text_input(
                "Cari",
                key="search",
                placeholder="Cari kota, state, atau produk",
                label_visibility="collapsed",
            )
        with c_icons:
            render_top_icons()
        with c_filter:
            with st.popover(f"Filter · {n_active}" if n_active else "Filter", icon=":material/add_box:", key="pop-filter"):
                render_filters()

if filtered.empty:
    with main:
        st.info(
            "Tidak ada data pengiriman yang cocok dengan filter atau pencarian saat ini. "
            "Kosongkan pencarian atau longgarkan filter."
        )
    st.stop()

# ------------------------------------------------------------------ metrics
n_rows = len(filtered)
lead = filtered["lead_time_days"]
avg_lead = float(lead.mean())
total_sales = float(filtered["sales"].sum())
total_profit = float(filtered["profit"].sum())
profitable_pct = float((filtered["profit"] > 0).mean() * 100)
mode_counts = filtered["ship_mode"].value_counts()

d_sales, vs_sales = yoy(filtered, "sales")
d_rows, vs_rows = yoy(filtered, "row_id", "count")
d_lead, vs_lead = yoy(filtered, "lead_time_days", "mean")
d_profit, vs_profit = yoy(filtered, "profit")

with main:
    with st.container(key="row-top"):
        col_left, col_right = st.columns([3.05, 1.1], gap="medium")

    with col_left:
        # ----------------------------------------------- balance overview
        with st.container(key="card-balance"):
            c_chart, c_kpi = st.columns([2.2, 1])
            with c_chart:
                with st.container(key="bal-chart"):
                    h_left, h_right = st.columns([1.25, 1])
                    with h_left:
                        render_balance_head(fmt_usd(total_profit), f"Profit bersih per hari pemesanan · {period}")
                    with h_right:
                        with st.popover(period, key="pop-year"):
                            st.markdown('<div class="pop-title">Periode</div>', unsafe_allow_html=True)
                            st.multiselect(
                                "Tahun (Order Year)", options=years_available, key="f_years", placeholder="Pilih tahun"
                            )
                        render_balance_tools()
                    st.plotly_chart(
                        build_weekday_balance(filtered, period),
                        width="stretch",
                        theme=None,
                        config=PLOTLY_CONFIG,
                    )
            with c_kpi:
                with st.container(key="bal-kpi"):
                    render_kpi_stack(
                        [
                            dict(label="Total sales", value=fmt_usd(total_sales), delta=d_sales, vs=vs_sales,
                                 note="Satu tahun terpilih"),
                            dict(label="Total kiriman", value=fmt_int(n_rows), delta=d_rows, vs=vs_rows,
                                 note="Satu tahun terpilih"),
                            dict(label="Rata-rata lead time", value=fmt_dec(avg_lead, 2), unit="hari",
                                 delta=d_lead, vs=vs_lead, good_when_up=False, note="Satu tahun terpilih"),
                        ]
                    )

        # ------------------------------------------------------- mid row
        within = int((lead <= 4).sum())
        mode_means = filtered.groupby("ship_mode")["lead_time_days"].mean()
        cat_means = filtered.groupby("category")["lead_time_days"].mean()
        mode_spread = float(mode_means.max() - mode_means.min()) if len(mode_means) > 1 else 0.0
        cat_spread = float(cat_means.max() - cat_means.min()) if len(cat_means) > 1 else 0.0
        if len(mode_means) > 1 and len(cat_means) > 1:
            tip = (
                f"Selisih antar moda mencapai {fmt_dec(mode_spread, 1)} hari, sedangkan antar kategori hanya "
                f"{fmt_dec(cat_spread, 2)} hari. Percepatan paling efektif lewat pemilihan layanan kirim."
            )
        else:
            tip = (
                f"Rata-rata lead time pada cakupan ini {fmt_dec(avg_lead, 2)} hari. "
                "Pilih lebih dari satu moda dan kategori untuk membandingkan sumber keterlambatan."
            )
        with st.container(key="row-mid"):
            c_limit, c_tips = st.columns([1, 1.08], gap="medium")
            with c_limit:
                with st.container(key="card-limit"):
                    render_limit(
                        "Kiriman dalam 4 hari",
                        "Target lead time maksimal",
                        within,
                        n_rows,
                        f"{fmt_int(within)} kiriman ({fmt_pct(within / n_rows * 100, 0)})",
                        fmt_int(n_rows),
                    )
            with c_tips:
                with st.container(key="card-tips"):
                    render_tips("Optimalkan rute dengan temuan ini", tip, "#heatmap")

        # ---------------------------------------------------- bottom row
        sub_sales = filtered.groupby("sub_category")["sales"].sum().sort_values(ascending=False)
        top_sub = sub_sales.head(6)
        palette = ["#F9A85B", "#FBC07F", "#F2E64C", "#C6DF4F", "#A3CF55", "#76B03A"]
        parts = [(name, val / total_sales * 100, palette[i]) for i, (name, val) in enumerate(top_sub.items())]
        rest = float(sub_sales.iloc[6:].sum())
        if rest > 0:
            parts.append(("Lainnya", rest / total_sales * 100, "#E9E9E9"))

        sla = {"Same Day": 0, "First Class": 2, "Second Class": 3, "Standard Class": 5}

        def goal_row(mode: str) -> dict | None:
            sub = filtered.loc[filtered["ship_mode"] == mode, "lead_time_days"]
            if sub.empty:
                return None
            done = int((sub <= sla[mode]).sum())
            pct = done / len(sub) * 100
            return dict(
                mode=mode,
                done=done,
                total=len(sub),
                done_txt=fmt_int(done),
                total_txt=fmt_int(len(sub)),
                color="" if pct >= 80 else "orange",
                cap=f"SLA ≤ {sla[mode]} hari · {fmt_pct(pct, 0)} tepat",
            )

        groups = []
        for label, modes in [("Layanan cepat", ["Same Day", "First Class"]), ("Layanan reguler", ["Second Class", "Standard Class"])]:
            rows = [r for r in (goal_row(m) for m in modes) if r]
            if rows:
                groups.append((label, rows))

        with st.container(key="row-bottom"):
            c_cost, c_health, c_goal = st.columns(3, gap="medium")
            with c_cost:
                with st.container(key="card-cost"):
                    render_cost("Komposisi sales", "Per sub-kategori", fmt_usd(total_sales), parts)
            with c_health:
                with st.container(key="card-health"):
                    render_health(
                        "Kesehatan profit",
                        "Status saat ini",
                        fmt_usd(total_profit),
                        d_profit if d_profit is not None else 0.0,
                        vs_profit or "periode terpilih",
                        profitable_pct,
                        "transaksi berakhir untung",
                        f"Berdasarkan {fmt_int(n_rows)} transaksi pada filter aktif, "
                        f"margin {fmt_pct(total_profit / total_sales * 100, 1)}.",
                    )
            with c_goal:
                with st.container(key="card-goal"):
                    render_goals("Target SLA per moda", groups)

    with col_right:
        with st.container(key="col-right"):
            with st.container(key="card-fleet"):
                top_states = filtered.groupby("state")["sales"].sum().sort_values(ascending=False).head(6)
                m1 = mode_counts.index[0]
                m2 = mode_counts.index[1] if len(mode_counts) > 1 else None

                def fleet(mode: str, label: str) -> dict:
                    sub = filtered.loc[filtered["ship_mode"] == mode, "lead_time_days"]
                    return dict(
                        label=label,
                        num=f"{len(sub):04d}"[-4:],
                        name=mode,
                        right=f"{fmt_pct(len(sub) / n_rows * 100, 0)} · {fmt_dec(float(sub.mean()), 1)} hari",
                    )

                render_fleet(
                    fleet(m1, "Moda dominan"),
                    fleet(m2, "Moda kedua") if m2 else None,
                    [
                        ("trend", "Tren", "#analisis"),
                        ("map", "Peta", "#peta"),
                        ("heat", "Matriks", "#heatmap"),
                        ("box", "Box", "#sebaran"),
                        ("dots", "Lainnya", "#profit"),
                    ],
                    [(s, STATE_ABBREV.get(s, s[:2].upper())) for s in top_states.index],
                )
            with st.container(key="card-tx"):
                render_card_title("Riwayat transaksi", "Pesanan terbaru pada filter aktif", anchor="transaksi")
                latest = filtered.sort_values(["order_date", "row_id"], ascending=False).head(8)
                render_transactions(
                    [
                        dict(
                            category=r.category,
                            name=r.product_name,
                            date=f"{r.order_date.day} {MONTHS_ID[r.order_date.month - 1]} {r.order_date.year}",
                            amount=("+" if r.profit >= 0 else "−") + fmt_usd(abs(r.profit)),
                            ok=r.profit >= 0,
                            status="Untung" if r.profit >= 0 else "Rugi",
                        )
                        for r in latest.itertuples()
                    ]
                )

    # ------------------------------------------------------------ analysis
    render_section_head(
        "Analisis mendalam",
        "Waktu → wilayah → produk → profitabilitas. Semua judul dihitung dari data yang sedang difilter.",
        anchor="analisis",
    )

    with st.container(key="card-trend"):
        spec = build_trend(filtered)
        render_card_head("01", "Dinamika waktu", spec.title, spec.meta)
        st.plotly_chart(spec.fig, width="stretch", theme=None, config=PLOTLY_CONFIG)
        render_insight(spec.insight)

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
                render_card_head("05", "Hierarki nilai", spec.title, spec.meta)
                st.plotly_chart(spec.fig, width="stretch", theme=None, config=PLOTLY_CONFIG)
                render_insight(spec.insight)

    with st.container(key="card-scatter"):
        spec = build_scatter(filtered)
        render_card_head("06", "Nilai vs profit", spec.title, spec.meta, anchor="profit")
        st.plotly_chart(spec.fig, width="stretch", theme=None, config=PLOTLY_CONFIG)
        render_insight(spec.insight)

    render_footer(fmt_int(len(df)))
