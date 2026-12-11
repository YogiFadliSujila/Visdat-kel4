"""Pembangun grafik Plotly beserta judul insight-driven dan interpretasinya.

Semua angka judul dihitung dari DataFrame yang sedang difilter, dengan guard
agar filter ekstrem (satu tahun, satu kota, satu moda) tidak menghasilkan klaim
yang menyesatkan.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.colors import make_colorscale, sample_colorscale

from formatting import (
    fmt_dec,
    fmt_int,
    fmt_pct,
    fmt_signed_pct,
    fmt_usd_compact,
)
from theme import MODE_COLORS, THEME_PALETTE, style_colorbar, style_plotly_fig

SHIP_MODES = ["Same Day", "First Class", "Second Class", "Standard Class"]
CATEGORIES = ["Furniture", "Office Supplies", "Technology"]

STATE_ABBREV = {
    "Alabama": "AL", "Alaska": "AK", "Arizona": "AZ", "Arkansas": "AR",
    "California": "CA", "Colorado": "CO", "Connecticut": "CT", "Delaware": "DE",
    "District of Columbia": "DC", "Florida": "FL", "Georgia": "GA", "Hawaii": "HI",
    "Idaho": "ID", "Illinois": "IL", "Indiana": "IN", "Iowa": "IA", "Kansas": "KS",
    "Kentucky": "KY", "Louisiana": "LA", "Maine": "ME", "Maryland": "MD",
    "Massachusetts": "MA", "Michigan": "MI", "Minnesota": "MN", "Mississippi": "MS",
    "Missouri": "MO", "Montana": "MT", "Nebraska": "NE", "Nevada": "NV",
    "New Hampshire": "NH", "New Jersey": "NJ", "New Mexico": "NM", "New York": "NY",
    "North Carolina": "NC", "North Dakota": "ND", "Ohio": "OH", "Oklahoma": "OK",
    "Oregon": "OR", "Pennsylvania": "PA", "Rhode Island": "RI",
    "South Carolina": "SC", "South Dakota": "SD", "Tennessee": "TN", "Texas": "TX",
    "Utah": "UT", "Vermont": "VT", "Virginia": "VA", "Washington": "WA",
    "West Virginia": "WV", "Wisconsin": "WI", "Wyoming": "WY",
}

_DIVERGING_LINE = "rgba(240, 127, 46, 0.75)"
_LINE = THEME_PALETTE["trend_line"]
_MUTED = THEME_PALETTE["text_muted"]
_FAINT = THEME_PALETTE["text_faint"]


@dataclass
class ChartSpec:
    fig: go.Figure
    title: str
    meta: str
    insight: str


def _present_modes(df: pd.DataFrame) -> list[str]:
    present = set(df["ship_mode"].unique())
    return [mode for mode in SHIP_MODES if mode in present]


def _style_axes_for_money(fig: go.Figure) -> go.Figure:
    fig.update_xaxes(tickprefix="$", tickformat=",.0f")
    fig.update_yaxes(tickprefix="$", tickformat=",.0f")
    return fig


def build_trend(df: pd.DataFrame) -> ChartSpec:
    yearly = (
        df.groupby("order_year", as_index=False)
        .agg(volume=("row_id", "count"), lead=("lead_time_days", "mean"))
        .sort_values("order_year")
    )
    avg_lead = df["lead_time_days"].mean()
    first, last = yearly.iloc[0], yearly.iloc[-1]
    n_years = len(yearly)

    growth = None
    if n_years >= 2 and first["volume"] > 0:
        growth = (last["volume"] / first["volume"] - 1) * 100
        arah = "naik" if growth >= 0 else "turun"
        title = (
            f"Volume {arah} {fmt_pct(abs(growth), 0)} dalam {n_years} tahun, "
            f"lead time bertahan ~{fmt_dec(avg_lead, 1)} hari"
        )
        insight = (
            f"Volume kiriman bergerak dari {fmt_int(first['volume'])} pada {int(first['order_year'])} "
            f"ke {fmt_int(last['volume'])} pada {int(last['order_year'])} "
            f"({fmt_signed_pct(growth, 0)}), tetapi rata-rata lead time hanya bergeser "
            f"tipis ke {fmt_dec(avg_lead, 2)} hari. Tambahan volume tidak diikuti perlambatan pengiriman."
        )
    else:
        title = f"Lead time stabil di {fmt_dec(avg_lead, 2)} hari pada periode terpilih"
        insight = (
            f"Pada periode ini rata-rata lead time berada di {fmt_dec(avg_lead, 2)} hari "
            f"dengan median {fmt_dec(df['lead_time_days'].median(), 0)} hari. "
            "Rentang tahun belum cukup untuk membaca arah pertumbuhan volume."
        )

    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            x=yearly["order_year"],
            y=yearly["volume"],
            name="Volume kiriman",
            marker=dict(
                color=THEME_PALETTE["trend_bar"],
                line=dict(color=THEME_PALETTE["trend_bar_line"], width=0),
                cornerradius=6,
            ),
            hovertemplate="<b>%{x}</b><br>%{y:,} kiriman<extra></extra>",
            yaxis="y2",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=yearly["order_year"],
            y=yearly["lead"],
            name="Rata-rata lead time",
            mode="lines+markers",
            line=dict(color=_LINE, width=3, shape="spline", smoothing=0.65),
            marker=dict(
                size=8,
                color=_LINE,
                line=dict(color="#FFFFFF", width=2),
            ),
            hovertemplate="<b>%{x}</b><br>%{y:.2f} hari<extra></extra>",
        )
    )

    style_plotly_fig(
        fig,
        height=430,
        xaxis_title="Tahun (order year)",
        yaxis_title="Rata-rata lead time (hari)",
        hovermode="x unified",
        margin=dict(l=6, r=34, t=34, b=6),
    )
    lead_ceiling = max(6, math.ceil(yearly["lead"].max()) + 1)
    fig.update_xaxes(dtick=1, tickformat="d")
    fig.update_yaxes(range=[0, lead_ceiling])
    fig.update_layout(
        bargap=0.55,
        yaxis2=dict(
            overlaying="y",
            side="right",
            showgrid=False,
            zeroline=False,
            rangemode="tozero",
            automargin=True,
            tickfont=dict(size=10.5, color=_FAINT),
        ),
    )

    return ChartSpec(
        fig=fig,
        title=title,
        meta=f"{fmt_int(len(df))} kiriman · {n_years} titik tahun",
        insight=insight,
    )


def build_map(df: pd.DataFrame) -> ChartSpec:
    state_df = (
        df.groupby("state", as_index=False)
        .agg(
            avg_lead=("lead_time_days", "mean"),
            shipments=("row_id", "count"),
            sales=("sales", "sum"),
        )
    )
    state_df["state_code"] = state_df["state"].map(STATE_ABBREV)
    state_df = state_df.dropna(subset=["state_code"])

    region_means = df.groupby("region")["lead_time_days"].mean().sort_values(ascending=False)
    top_region = region_means.index[0]
    top_region_val = region_means.iloc[0]

    if len(region_means) >= 2:
        spread = region_means.max() - region_means.min()
        title = (
            f"Selisih antar wilayah hanya {fmt_dec(spread, 2)} hari — "
            f"{top_region} tertinggi"
        )
    else:
        title = f"{top_region}: rata-rata lead time {fmt_dec(top_region_val, 2)} hari"

    reliable = state_df[state_df["shipments"] >= 20]
    if len(reliable) >= 2:
        high = reliable.loc[reliable["avg_lead"].idxmax()]
        low = reliable.loc[reliable["avg_lead"].idxmin()]
        insight = (
            f"Pada level state, {high['state']} mencatat rata-rata tertinggi "
            f"({fmt_dec(high['avg_lead'], 2)} hari) dan {low['state']} terendah "
            f"({fmt_dec(low['avg_lead'], 2)} hari). Selisihnya sempit, sehingga "
            "bottleneck lebih ditentukan moda kirim daripada lokasi."
        )
    elif len(state_df) >= 2:
        high = state_df.loc[state_df["avg_lead"].idxmax()]
        low = state_df.loc[state_df["avg_lead"].idxmin()]
        insight = (
            f"Rata-rata tertinggi ada di {high['state']} ({fmt_dec(high['avg_lead'], 2)} hari) "
            f"dan terendah di {low['state']} ({fmt_dec(low['avg_lead'], 2)} hari). "
            "Jumlah kiriman per state masih kecil, jadi angka ini perlu dibaca hati-hati."
        )
    else:
        insight = (
            f"Filter ini hanya menyisakan {len(state_df)} state, sehingga peta belum "
            "cukup untuk membandingkan wilayah."
        )

    if state_df.empty:
        fig = go.Figure()
        fig.add_annotation(
            text="Tidak ada state yang dapat dipetakan pada filter ini",
            showarrow=False,
            font=dict(color=_MUTED, size=12),
        )
    else:
        fig = px.choropleth(
            state_df,
            locations="state_code",
            locationmode="USA-states",
            scope="usa",
            color="avg_lead",
            hover_name="state",
            hover_data={
                "state_code": False,
                "avg_lead": ":.2f",
                "shipments": ":,",
                "sales": ":,.0f",
            },
            color_continuous_scale=THEME_PALETTE["sequential_scale"],
        )
        style_plotly_fig(
            fig,
            height=420,
            is_geo=True,
            margin=dict(l=0, r=4, t=0, b=0),
        )
        style_colorbar(fig, "Hari", length=0.62)

    return ChartSpec(
        fig=fig,
        title=title,
        meta=f"{len(state_df)} state · rata-rata {fmt_dec(df['lead_time_days'].mean(), 2)} hari",
        insight=insight,
    )


def build_heatmap(df: pd.DataFrame) -> ChartSpec:
    modes = _present_modes(df)
    categories = [c for c in CATEGORIES if c in set(df["category"].unique())]
    pivot = df.pivot_table(
        index="category",
        columns="ship_mode",
        values="lead_time_days",
        aggfunc="mean",
        observed=True,
    )
    pivot = pivot.reindex(index=categories, columns=modes)

    cat_means = df.groupby("category", observed=True)["lead_time_days"].mean()
    mode_means = df.groupby("ship_mode", observed=True)["lead_time_days"].mean()
    cat_spread = float(cat_means.max() - cat_means.min()) if len(cat_means) >= 2 else 0.0
    mode_spread = float(mode_means.max() - mode_means.min()) if len(mode_means) >= 2 else 0.0

    if len(mode_means) >= 2 and len(cat_means) >= 2 and mode_spread >= max(cat_spread * 3, 0.5):
        title = (
            f"Kategori nyaris tak berpengaruh; moda menentukan "
            f"selisih {fmt_dec(mode_spread, 1)} hari"
        )
    elif len(mode_means) >= 2:
        title = f"Moda menentukan selisih {fmt_dec(mode_spread, 1)} hari pada kategori terpilih"
    elif len(cat_means) >= 2:
        title = f"Rentang antar kategori {fmt_dec(cat_spread, 2)} hari pada moda terpilih"
    else:
        title = f"Lead time {fmt_dec(df['lead_time_days'].mean(), 2)} hari pada kombinasi terpilih"

    if len(cat_means) >= 2 and len(mode_means) >= 2:
        slow_mode = mode_means.idxmax()
        fast_mode = mode_means.idxmin()
        insight = (
            f"Rentang antar kategori hanya {fmt_dec(cat_spread, 2)} hari, sementara "
            f"{slow_mode} dan {fast_mode} berselisih {fmt_dec(mode_spread, 2)} hari. "
            "Prioritas perbaikan ada di pemilihan layanan, bukan kategori produk."
        )
    elif len(mode_means) >= 2:
        slow_mode = mode_means.idxmax()
        fast_mode = mode_means.idxmin()
        insight = (
            f"Dengan satu kategori terpilih, {slow_mode} dan {fast_mode} berselisih "
            f"{fmt_dec(mode_spread, 2)} hari. Perbedaan durasi sepenuhnya ditentukan "
            "moda pengiriman."
        )
    elif len(cat_means) >= 2:
        slow_cat = cat_means.idxmax()
        fast_cat = cat_means.idxmin()
        insight = (
            f"Dengan satu moda terpilih, {slow_cat} dan {fast_cat} hanya berselisih "
            f"{fmt_dec(cat_spread, 2)} hari. Kategori produk bukan faktor utama lead time."
        )
    else:
        insight = (
            f"Dengan satu kategori dan satu moda terpilih, rata-rata lead time berada di "
            f"{fmt_dec(df['lead_time_days'].mean(), 2)} hari."
        )

    fig = px.imshow(
        pivot,
        aspect="auto",
        color_continuous_scale=THEME_PALETTE["heat_scale"],
    )
    text_values = [
        [
            "—" if pd.isna(value) else f"{value:.2f}".replace(".", ",")
            for value in row
        ]
        for row in pivot.to_numpy()
    ]
    fig.update_traces(
        text=text_values,
        texttemplate="%{text}",
        textfont=dict(size=12, color="#FFFFFF"),
    )
    style_plotly_fig(fig, height=420, margin=dict(l=6, r=6, t=26, b=6))
    fig.update_xaxes(side="top", tickangle=0)
    fig.update_layout(coloraxis_showscale=False, xaxis_title="", yaxis_title="")

    return ChartSpec(
        fig=fig,
        title=title,
        meta=f"{len(categories)} kategori × {len(modes)} moda",
        insight=insight,
    )


def build_box(df: pd.DataFrame) -> ChartSpec:
    modes = _present_modes(df)
    medians = df.groupby("ship_mode")["lead_time_days"].median().reindex(modes)
    med_text = " / ".join(f"{value:.0f}" for value in medians.dropna())

    if len(modes) == 4:
        title = f"Empat moda, empat profil waktu: {med_text} hari"
    else:
        title = f"Median waktu kirim: {med_text} hari"

    counts = df["ship_mode"].value_counts(normalize=True) * 100
    top_mode = counts.index[0]
    top_share = counts.iloc[0]
    fastest_mode = medians.idxmin()
    fastest_median = medians.min()

    if top_mode == fastest_mode:
        insight = (
            f"Hanya {top_mode} yang tersisa pada filter ini: {fmt_pct(top_share, 1)} "
            f"kiriman dengan median {fmt_dec(medians.loc[top_mode], 0)} hari. "
            "Perbandingan antar moda baru muncul saat lebih dari satu moda dipilih."
        )
    else:
        insight = (
            f"{top_mode} menampung {fmt_pct(top_share, 1)} kiriman dengan median "
            f"{fmt_dec(medians.loc[top_mode], 0)} hari, sedangkan {fastest_mode} berada di "
            f"median {fmt_dec(fastest_median, 0)} hari. Sebaran yang sempit menandakan SLA "
            "tiap moda relatif konsisten."
        )

    fig = px.box(
        df,
        x="ship_mode",
        y="lead_time_days",
        color="ship_mode",
        points="outliers",
        category_orders={"ship_mode": modes},
        color_discrete_map=MODE_COLORS,
    )
    fig.update_traces(
        width=0.52,
        marker=dict(size=4, opacity=0.5),
        line=dict(width=2),
    )
    style_plotly_fig(
        fig,
        height=400,
        xaxis_title="Moda pengiriman (ship mode)",
        yaxis_title="Lead time (hari)",
        showlegend=False,
        margin=dict(l=6, r=6, t=16, b=6),
    )
    fig.add_hline(
        y=float(df["lead_time_days"].mean()),
        line_width=1,
        line_dash="dot",
        line_color="rgba(23, 23, 28, 0.25)",
    )

    return ChartSpec(
        fig=fig,
        title=title,
        meta=(
            f"{fmt_int(len(df))} titik · median "
            f"{fmt_dec(medians.min(), 0)}–{fmt_dec(medians.max(), 0)} hari"
        ),
        insight=insight,
    )


def build_treemap(df: pd.DataFrame) -> ChartSpec:
    region_sales = df.groupby("region")["sales"].sum().sort_values(ascending=False)
    total_sales = float(region_sales.sum())
    top_regions = region_sales.head(2)
    top2_share = float(top_regions.sum() / total_sales * 100) if total_sales else 0.0

    if len(region_sales) >= 2:
        title = (
            f"{region_sales.index[0]} dan {region_sales.index[1]} menyumbang "
            f"{fmt_pct(top2_share, 0)} nilai kiriman"
        )
        insight = (
            f"Dua region teratas memegang {fmt_pct(top2_share, 0)} dari "
            f"{fmt_usd_compact(total_sales)} nilai kiriman. Ukuran blok menunjukkan "
            "kontribusi sales per state, sementara warnanya menunjukkan rata-rata "
            "lead time."
        )
    else:
        title = f"{region_sales.index[0]} memegang seluruh nilai kiriman pada filter ini"
        insight = (
            f"Dengan satu region terpilih, seluruh {fmt_usd_compact(total_sales)} nilai "
            "kiriman terkonsentrasi di sana. Warna blok tetap membantu melihat state "
            "dengan lead time lebih panjang."
        )

    leaf_count = int(df.groupby(["region", "state"], observed=True).ngroups)
    scale = THEME_PALETTE["treemap_scale"]
    fig = px.treemap(
        df,
        path=[px.Constant("Semua region"), "region", "state"],
        values="sales",
        color="lead_time_days",
        hover_data={"sales": ":,.0f", "lead_time_days": ":.2f"},
        color_continuous_scale=scale,
    )
    # Akar implisit Plotly selalu digambar abu-abu gelap dan mengabaikan
    # root_color, jadi akar dibuat eksplisit lalu warna tiap simpul dihitung
    # manual agar akar bisa putih. Skala warna tetap dipetakan ke colorbar.
    trace = fig.data[0]
    values = [float(v) for v in trace.marker.colors]
    lo, hi = min(values), max(values)
    colorscale = make_colorscale(scale)
    trace.marker.colors = [
        "#FFFFFF" if parent == "" else sample_colorscale(
            colorscale, [(value - lo) / (hi - lo) if hi > lo else 0.5]
        )[0]
        for value, parent in zip(values, trace.parents)
    ]
    fig.update_coloraxes(cmin=lo, cmax=hi)
    fig.update_traces(
        marker=dict(line=dict(width=2, color="#FFFFFF"), cornerradius=8),
        textfont=dict(
            size=12,
            color=[THEME_PALETTE["text_muted"] if parent == "" else "#2A2A2A" for parent in trace.parents],
        ),
        textinfo="label",
    )
    style_plotly_fig(
        fig,
        height=400,
        showlegend=False,
        margin=dict(l=2, r=2, t=2, b=2),
    )
    fig.update_layout(uniformtext=dict(minsize=11, mode="hide"))
    style_colorbar(fig, "Hari", length=0.6)

    return ChartSpec(
        fig=fig,
        title=title,
        meta=f"{fmt_usd_compact(total_sales)} nilai · {leaf_count} simpul",
        insight=insight,
    )


def build_scatter(df: pd.DataFrame) -> ChartSpec:
    loss_pct = float((df["profit"] < 0).mean() * 100)
    high_discount = df[df["discount"] >= 0.4]
    high_loss_pct = (
        float((high_discount["profit"] < 0).mean() * 100) if len(high_discount) else 0.0
    )

    if len(high_discount) >= 20:
        title = f"Diskon ≥40%: {fmt_pct(high_loss_pct, 1)} transaksi berakhir rugi"
        insight = (
            f"Dari {fmt_int(len(high_discount))} transaksi berdiskon ≥40%, "
            f"{fmt_int((high_discount['profit'] < 0).sum())} di antaranya mencatat profit negatif. "
            "Garis putus-putus menandai titik impas; ukuran titik menunjukkan kuantitas."
        )
    elif loss_pct <= 0:
        title = "Seluruh transaksi pada filter ini membukukan profit positif"
        insight = (
            "Tidak ada titik di bawah garis impas. Warna menunjukkan tingkat diskon dan "
            "ukuran titik menunjukkan kuantitas barang."
        )
    else:
        title = f"{fmt_pct(loss_pct, 1)} transaksi pada filter ini berakhir rugi"
        insight = (
            f"Sebanyak {fmt_pct(loss_pct, 1)} transaksi berakhir negatif. Warna titik "
            "menunjukkan diskon, ukurannya kuantitas, dan garis putus-putus adalah titik impas."
        )

    fig = px.scatter(
        df,
        x="sales",
        y="profit",
        color="discount",
        size="quantity",
        hover_name="city",
        hover_data={
            "state": True,
            "ship_mode": True,
            "sales": ":,.0f",
            "profit": ":,.0f",
            "discount": ":.0%",
            "quantity": True,
        },
        color_continuous_scale=THEME_PALETTE["discount_scale"],
        range_color=(0, 0.8),
        size_max=13,
        opacity=0.72,
        render_mode="webgl",
    )
    fig.update_traces(marker=dict(line=dict(width=0)))
    style_plotly_fig(
        fig,
        height=460,
        xaxis_title="Nilai pengiriman / sales ($)",
        yaxis_title="Profit ($)",
        showlegend=False,
        margin=dict(l=6, r=6, t=10, b=6),
    )
    _style_axes_for_money(fig)
    fig.add_hline(
        y=0,
        line_width=1,
        line_dash="dot",
        line_color=_DIVERGING_LINE,
    )
    style_colorbar(fig, "Diskon", length=0.7, tickformat=".0%")

    return ChartSpec(
        fig=fig,
        title=title,
        meta=f"{fmt_int(len(df))} transaksi · {fmt_pct(loss_pct, 1)} rugi",
        insight=insight,
    )


WEEKDAYS_ID = ["Min", "Sen", "Sel", "Rab", "Kam", "Jum", "Sab"]
WEEKDAYS_FULL = ["Minggu", "Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu"]


def build_weekday_balance(df: pd.DataFrame, period: str) -> go.Figure:
    """Bar untung (positif) dan rugi (negatif) per hari pemesanan, gaya 'balance overview'.

    Hanya hari dengan profit bersih tertinggi yang diwarnai; hari lain abu-abu,
    dan tooltip hari tersebut dipasang sebagai anotasi.
    """
    work = df.assign(dow=(df["order_date"].dt.dayofweek + 1) % 7)  # 0 = Minggu
    gain = work[work["profit"] > 0].groupby("dow")["profit"].sum().reindex(range(7), fill_value=0) / 1000
    loss = work[work["profit"] < 0].groupby("dow")["profit"].sum().reindex(range(7), fill_value=0) / 1000
    net = gain + loss
    shipments = work.groupby("dow")["row_id"].count().reindex(range(7), fill_value=0)
    focus = int(net.idxmax())

    gray = THEME_PALETTE["gray_bar"]
    hatch = dict(
        shape=["/" if d == focus else "" for d in range(7)],
        fgcolor="rgba(255,255,255,0.55)",
        size=8,
        solidity=0.3,
    )
    gain_colors = [THEME_PALETTE["lime"] if d == focus else gray for d in range(7)]
    loss_colors = [THEME_PALETTE["orange"] if d == focus else gray for d in range(7)]
    custom = [[WEEKDAYS_FULL[d], shipments[d], net[d]] for d in range(7)]

    fig = go.Figure()
    fig.add_trace(
        go.Bar(
            x=WEEKDAYS_ID,
            y=gain.values,
            name="Untung",
            marker=dict(color=gain_colors, pattern=hatch,
                        cornerradius=6, line=dict(width=0)),
            customdata=custom,
            hovertemplate="<b>%{customdata[0]}</b><br>Untung $%{y:,.1f} rb<br>"
                          "%{customdata[1]:,} kiriman<extra></extra>",
        )
    )
    fig.add_trace(
        go.Bar(
            x=WEEKDAYS_ID,
            y=loss.values,
            name="Rugi",
            marker=dict(color=loss_colors, pattern=hatch,
                        cornerradius=6, line=dict(width=0)),
            customdata=custom,
            hovertemplate="<b>%{customdata[0]}</b><br>Rugi $%{y:,.1f} rb<extra></extra>",
        )
    )
    # Topi kuning tipis = profit bersih, meniru seri ketiga pada referensi.
    fig.add_trace(
        go.Bar(
            x=WEEKDAYS_ID,
            y=[max(net.max(), 1) * 0.07 if d == focus else 0 for d in range(7)],
            base=gain.values,
            name="Profit bersih",
            marker=dict(color=THEME_PALETTE["yellow"], cornerradius=6, line=dict(width=0)),
            hoverinfo="skip",
        )
    )
    style_plotly_fig(fig, height=360, showlegend=False, hovermode="closest", margin=dict(l=4, r=4, t=8, b=4))
    fig.update_layout(barmode="relative", bargap=0.32)
    fig.update_yaxes(ticksuffix=" rb", zeroline=True, zerolinecolor=THEME_PALETTE["border_strong"], zerolinewidth=1)

    fmt = lambda v: f"${abs(v):,.1f} rb".replace(",", "#").replace(".", ",").replace("#", ".")
    fig.add_annotation(
        x=WEEKDAYS_ID[focus],
        y=float(gain[focus]),
        xshift=58 if focus < 5 else -58,
        yshift=26,
        xanchor="left" if focus < 5 else "right",
        yanchor="bottom",
        showarrow=False,
        align="left",
        bgcolor="#FFFFFF",
        bordercolor="#ECECEC",
        borderwidth=1,
        borderpad=8,
        font=dict(size=11, color=THEME_PALETTE["text_primary"]),
        text=(
            f"<span style='color:#9A9A9A'>{WEEKDAYS_FULL[focus]}, {period}</span><br>"
            f"<span style='color:#F2E64C'>●</span> Bersih&nbsp;&nbsp;<b>{fmt(net[focus])}</b><br>"
            f"<span style='color:#8BC34A'>●</span> Untung&nbsp;&nbsp;<b>{fmt(gain[focus])}</b><br>"
            f"<span style='color:#F9A85B'>●</span> Rugi&nbsp;&nbsp;&nbsp;&nbsp;<b>{fmt(loss[focus])}</b>"
        ),
    )
    return fig
