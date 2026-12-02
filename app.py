from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# -----------------------------------------------------------------------------
# Page Configuration (Responsive for Desktop & Mobile)
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Omni-Channel Executive BI",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for clean light-mode executive KPI cards
st.markdown(
    """
    <style>
    div[data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-left: 4px solid #4F46E5;
        padding: 16px 20px;
        border-radius: 10px;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.06);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# Data Loading via Relative Path + Caching
# -----------------------------------------------------------------------------
DATA_PATH = Path(__file__).parent / "data" / "ecommerce_omnichannel.csv"


@st.cache_data
def load_data(file_path: Path) -> pd.DataFrame:
    df = pd.read_csv(file_path)
    df["Order_Date"] = pd.to_datetime(df["Order_Date"])
    df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)
    df["Profit_Margin"] = (df["Net_Profit"] / df["Revenue"]) * 100
    df["ROAS"] = df["Revenue"] / df["Ad_Spend"]
    return df


if not DATA_PATH.exists():
    st.error(f"Dataset not found at `{DATA_PATH}`. Ensure `data/ecommerce_omnichannel.csv` exists.")
    st.stop()

raw_df = load_data(DATA_PATH)

# -----------------------------------------------------------------------------
# Sidebar Filters (4 Interactive Filters)
# -----------------------------------------------------------------------------
st.sidebar.header("Executive Filters")
st.sidebar.caption("Filter omni-channel performance across markets and channels.")

min_date = raw_df["Order_Date"].min().date()
max_date = raw_df["Order_Date"].max().date()

date_range = st.sidebar.date_input(
    "1. Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

all_channels = sorted(raw_df["Sales_Channel"].unique().tolist())
selected_channels = st.sidebar.multiselect(
    "2. Sales Channel",
    options=all_channels,
    default=all_channels,
)

all_regions = sorted(raw_df["Market_Region"].unique().tolist())
selected_regions = st.sidebar.multiselect(
    "3. Market Region",
    options=all_regions,
    default=all_regions,
)

all_lines = sorted(raw_df["Product_Line"].unique().tolist())
selected_lines = st.sidebar.multiselect(
    "4. Product Line",
    options=all_lines,
    default=all_lines,
)

# Handle partial date input while user picks start/end date
if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

filtered_df = raw_df[
    (raw_df["Order_Date"].dt.date >= start_date)
    & (raw_df["Order_Date"].dt.date <= end_date)
    & (raw_df["Sales_Channel"].isin(selected_channels))
    & (raw_df["Market_Region"].isin(selected_regions))
    & (raw_df["Product_Line"].isin(selected_lines))
].copy()

# -----------------------------------------------------------------------------
# Header
# -----------------------------------------------------------------------------
st.title("🛍️ Omni-Channel E-Commerce Executive Dashboard")
st.caption(
    f"Global Commercial Performance | Period: **{start_date}** to **{end_date}** "
    f"| Active Transactions: **{len(filtered_df):,}** of {len(raw_df):,}"
)

# -----------------------------------------------------------------------------
# Empty-State Handling
# -----------------------------------------------------------------------------
if filtered_df.empty:
    st.warning(
        "**No transactions match your active filter combination.**\n\n"
        "Please select at least one **Sales Channel**, **Market Region**, and **Product Line**, "
        "or expand the **Order Date Range** in the sidebar."
    )
    st.stop()

# -----------------------------------------------------------------------------
# KPI Metric Cards (4 KPIs with Executive Targets & Deltas)
# -----------------------------------------------------------------------------
total_revenue = filtered_df["Revenue"].sum()
total_profit = filtered_df["Net_Profit"].sum()
total_ad_spend = filtered_df["Ad_Spend"].sum()

net_margin = (total_profit / total_revenue) * 100 if total_revenue > 0 else 0.0
overall_roas = (total_revenue / total_ad_spend) if total_ad_spend > 0 else 0.0

TARGET_MARGIN = 22.0
TARGET_ROAS = 8.50
scale_factor = len(filtered_df) / len(raw_df)
target_revenue = 100000.0 * scale_factor
target_profit = 25000.0 * scale_factor

rev_delta = ((total_revenue - target_revenue) / target_revenue) * 100 if target_revenue else 0
prof_delta = ((total_profit - target_profit) / target_profit) * 100 if target_profit else 0
margin_delta = net_margin - TARGET_MARGIN
roas_delta = overall_roas - TARGET_ROAS

kpi1, kpi2, kpi3, kpi4 = st.columns(4)
kpi1.metric(
    label="Gross Revenue",
    value=f"${total_revenue:,.0f}",
    delta=f"{rev_delta:+.1f}% vs Target",
)
kpi2.metric(
    label="Net Profit",
    value=f"${total_profit:,.0f}",
    delta=f"{prof_delta:+.1f}% vs Target",
)
kpi3.metric(
    label="Net Profit Margin",
    value=f"{net_margin:.1f}%",
    delta=f"{margin_delta:+.1f}% vs {TARGET_MARGIN:.0f}% Target",
)
kpi4.metric(
    label="Blended ROAS",
    value=f"{overall_roas:.2f}x",
    delta=f"{roas_delta:+.2f}x vs {TARGET_ROAS:.1f}x Target",
)

st.divider()

# -----------------------------------------------------------------------------
# Automated Executive Insight Callout
# -----------------------------------------------------------------------------
top_channel = filtered_df.groupby("Sales_Channel")["Net_Profit"].sum().idxmax()
top_channel_profit = filtered_df.groupby("Sales_Channel")["Net_Profit"].sum().max()

top_line = filtered_df.groupby("Product_Line")["Revenue"].sum().idxmax()
top_line_rev = filtered_df.groupby("Product_Line")["Revenue"].sum().max()

heavy_promo = filtered_df[filtered_df["Discount_Rate"] >= 0.25]
std_promo = filtered_df[filtered_df["Discount_Rate"] < 0.25]

if not heavy_promo.empty and not std_promo.empty:
    heavy_margin = (heavy_promo["Net_Profit"].sum() / heavy_promo["Revenue"].sum()) * 100
    std_margin = (std_promo["Net_Profit"].sum() / std_promo["Revenue"].sum()) * 100
    promo_note = (
        f"Transactions with **≥25% discount** ({len(heavy_promo)} orders) posted a **{heavy_margin:.1f}% net margin** "
        f"versus **{std_margin:.1f}%** on standard-discount orders."
    )
else:
    promo_note = "Selected slice shows disciplined promotional pricing with positive unit margins."

st.info(
    f"**Automated Executive Insight:** **{top_channel}** is the #1 profit engine (**${top_channel_profit:,.0f}** net profit), "
    f"while **{top_line}** leads top-line revenue at **${top_line_rev:,.0f}**. {promo_note}"
)

# Color Palette: Indigo, Teal, Coral, Rose
PALETTE = ["#4F46E5", "#0D9488", "#F97316", "#E11D48"]

# -----------------------------------------------------------------------------
# Row 1 of Interactive Plotly Visuals: Trend + Comparison
# -----------------------------------------------------------------------------
col_trend, col_comp = st.columns(2)

with col_trend:
    st.subheader("1. Monthly Revenue & Net Profit Trajectory")
    monthly_df = (
        filtered_df.groupby("Month", as_index=False)[["Revenue", "Net_Profit"]]
        .sum()
        .sort_values("Month")
    )
    fig_trend = go.Figure()
    fig_trend.add_trace(
        go.Scatter(
            x=monthly_df["Month"],
            y=monthly_df["Revenue"],
            mode="lines+markers",
            name="Gross Revenue ($)",
            line=dict(color="#4F46E5", width=3),
            fill="tozeroy",
            fillcolor="rgba(79, 70, 229, 0.10)",
        )
    )
    fig_trend.add_trace(
        go.Scatter(
            x=monthly_df["Month"],
            y=monthly_df["Net_Profit"],
            mode="lines+markers",
            name="Net Profit ($)",
            line=dict(color="#0D9488", width=3),
        )
    )
    fig_trend.update_layout(
        template="plotly_white",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=20, b=10),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        hovermode="x unified",
        yaxis_title="USD ($)",
    )
    st.plotly_chart(fig_trend, use_container_width=True)

with col_comp:
    st.subheader("2. Channel Performance by Product Line")
    comp_df = (
        filtered_df.groupby(["Sales_Channel", "Product_Line"], as_index=False)[["Revenue", "Net_Profit"]]
        .sum()
    )
    fig_comp = px.bar(
        comp_df,
        x="Sales_Channel",
        y="Revenue",
        color="Product_Line",
        barmode="group",
        text_auto=".2s",
        color_discrete_sequence=PALETTE,
        hover_data={"Net_Profit": ":$,.2f", "Revenue": ":$,.2f"},
    )
    fig_comp.update_layout(
        template="plotly_white",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=20, b=10),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        yaxis_title="Revenue ($)",
        xaxis_title="",
    )
    st.plotly_chart(fig_comp, use_container_width=True)

# -----------------------------------------------------------------------------
# Row 2 of Interactive Plotly Visuals: Relationship + Hierarchical Drilldown
# -----------------------------------------------------------------------------
col_rel, col_drill = st.columns(2)

with col_rel:
    st.subheader("3. Promotional Discount vs. Net Margin")
    fig_rel = px.scatter(
        filtered_df,
        x="Discount_Rate",
        y="Profit_Margin",
        size="Revenue",
        color="Sales_Channel",
        hover_name="Product_Line",
        hover_data={
            "Transaction_ID": True,
            "Revenue": ":$,.2f",
            "Net_Profit": ":$,.2f",
            "Discount_Rate": ":.0%",
        },
        color_discrete_sequence=PALETTE,
    )
    fig_rel.add_hline(
        y=0,
        line_dash="dash",
        line_color="#E11D48",
        annotation_text="Break-Even Threshold (0%)",
        annotation_position="bottom left",
    )
    fig_rel.update_layout(
        template="plotly_white",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=20, b=10),
        xaxis_tickformat=".0%",
        yaxis_title="Net Profit Margin (%)",
        xaxis_title="Promotional Discount Rate",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    st.plotly_chart(fig_rel, use_container_width=True)

with col_drill:
    st.subheader("4. Market & Channel Drilldown (Click to Zoom)")
    fig_drill = px.treemap(
        filtered_df,
        path=[px.Constant("Global Portfolio"), "Market_Region", "Sales_Channel", "Product_Line"],
        values="Revenue",
        color="Profit_Margin",
        color_continuous_scale="Tealrose_r",
        color_continuous_midpoint=15,
        hover_data={"Revenue": ":$,.0f", "Profit_Margin": ":.1f"},
    )
    fig_drill.update_layout(
        template="plotly_white",
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=20, b=10),
        coloraxis_colorbar=dict(title="Margin %"),
    )
    st.plotly_chart(fig_drill, use_container_width=True)

# -----------------------------------------------------------------------------
# Filtered Data Preview & CSV Export
# -----------------------------------------------------------------------------
st.divider()
export_col1, export_col2 = st.columns([3, 1])

with export_col1:
    with st.expander("View Filtered Transaction Ledger"):
        display_df = filtered_df.copy()
        display_df["Order_Date"] = display_df["Order_Date"].dt.strftime("%Y-%m-%d")
        display_df["Profit_Margin"] = display_df["Profit_Margin"].round(1)
        display_df["ROAS"] = display_df["ROAS"].round(2)
        st.dataframe(display_df, use_container_width=True, hide_index=True)

with export_col2:
    csv_bytes = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="⬇️ Download Filtered CSV",
        data=csv_bytes,
        file_name="filtered_omnichannel_bi_data.csv",
        mime="text/csv",
        use_container_width=True,
    )
