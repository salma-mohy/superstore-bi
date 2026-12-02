"""Superstore Executive BI Dashboard (Streamlit + Plotly)."""
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Superstore BI Dashboard", page_icon="📊", layout="wide")

DATA_PATH = Path(__file__).parent / "data" / "Superstore.csv"  # relative path = cloud-safe
MARGIN_TARGET = 12.0  # target profit margin (%), used as a KPI benchmark


@st.cache_data
def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH, encoding="latin1")
    df["Order Date"] = pd.to_datetime(df["Order Date"], format="%d-%m-%Y")
    df["Year"] = df["Order Date"].dt.year
    df["Month"] = df["Order Date"].dt.to_period("M").dt.to_timestamp()
    return df


def kpis(d: pd.DataFrame) -> dict:
    sales, profit = d["Sales"].sum(), d["Profit"].sum()
    return {
        "sales": sales,
        "profit": profit,
        "margin": (profit / sales * 100) if sales else 0.0,
        "orders": d["Order ID"].nunique(),
        "discount": d["Discount"].mean() * 100 if len(d) else 0.0,
    }


def pct_change(new: float, old: float):
    if not old:
        return None
    return f"{(new - old) / abs(old) * 100:+.1f}% vs previous year"


df = load_data()

# ---------------- Sidebar filters ----------------
st.sidebar.header("🔎 Filters")
years = sorted(df["Year"].unique())
year_choice = st.sidebar.selectbox("Year", ["All years"] + [int(y) for y in years])
regions = st.sidebar.multiselect("Region", sorted(df["Region"].unique()), default=sorted(df["Region"].unique()))
categories = st.sidebar.multiselect("Category", sorted(df["Category"].unique()), default=sorted(df["Category"].unique()))
segments = st.sidebar.multiselect("Segment", sorted(df["Segment"].unique()), default=sorted(df["Segment"].unique()))

base = df[df["Region"].isin(regions) & df["Category"].isin(categories) & df["Segment"].isin(segments)]
filtered = base if year_choice == "All years" else base[base["Year"] == year_choice]

st.title("📊 Superstore Executive Dashboard")
st.caption("Real dataset: Superstore Sales (Kaggle), 2011–2014 · Currency: USD")

# Guard against empty filters (no Python traceback for the user)
if filtered.empty:
    st.warning("No data matches the selected filters. Please widen your selection.")
    st.stop()

# ---------------- KPI cards ----------------
cur = kpis(filtered)
prev = None
if year_choice != "All years":
    prev_df = base[base["Year"] == year_choice - 1]
    prev = kpis(prev_df) if not prev_df.empty else None

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Total Sales", f"${cur['sales']:,.0f}", pct_change(cur["sales"], prev["sales"]) if prev else None)
c2.metric("Total Profit", f"${cur['profit']:,.0f}", pct_change(cur["profit"], prev["profit"]) if prev else None)
c3.metric("Profit Margin", f"{cur['margin']:.1f}%", f"{cur['margin'] - MARGIN_TARGET:+.1f} pts vs {MARGIN_TARGET:.0f}% target")
c4.metric("Orders", f"{cur['orders']:,}", pct_change(cur["orders"], prev["orders"]) if prev else None)
c5.metric("Avg Discount", f"{cur['discount']:.1f}%")
if year_choice == "All years":
    st.caption("Pick a single year in the sidebar to see year-over-year changes on the cards.")

# ---------------- Automated insight ----------------
sub = filtered.groupby("Sub-Category")["Profit"].sum().sort_values()
reg = filtered.groupby("Region")["Profit"].sum().sort_values()
high_disc = filtered[filtered["Discount"] > 0.2]
lines = [
    f"Best region by profit: **{reg.index[-1]}** (${reg.iloc[-1]:,.0f}).",
    f"Weakest sub-category: **{sub.index[0]}** (${sub.iloc[0]:,.0f} profit).",
]
if len(high_disc):
    lines.append(
        f"Orders with discount above 20% earned **${high_disc['Profit'].sum():,.0f}** profit "
        f"across {len(high_disc):,} line items."
    )
if cur["margin"] < MARGIN_TARGET:
    st.error("🚨 **Automated Insight:** margin is below target.  \n" + "  \n".join(lines))
else:
    st.success("💡 **Automated Insight:** margin is on or above target.  \n" + "  \n".join(lines))

# ---------------- Charts ----------------
monthly = filtered.groupby("Month")[["Sales", "Profit"]].sum().reset_index()
fig_trend = px.line(monthly, x="Month", y=["Sales", "Profit"], markers=True, title="Monthly Sales & Profit Trend")
fig_trend.update_layout(legend_title_text="", yaxis_title="USD")
st.plotly_chart(fig_trend, width="stretch")

left, right = st.columns(2)

subp = filtered.groupby("Sub-Category")["Profit"].sum().reset_index().sort_values("Profit")
subp["Result"] = subp["Profit"].apply(lambda v: "Profit" if v >= 0 else "Loss")
fig_bar = px.bar(
    subp, x="Profit", y="Sub-Category", orientation="h", color="Result",
    color_discrete_map={"Profit": "#2ECC71", "Loss": "#E74C3C"},
    title="Profit by Sub-Category (red = losing money)",
)
left.plotly_chart(fig_bar, width="stretch")

fig_scatter = px.scatter(
    filtered, x="Discount", y="Profit", color="Category", opacity=0.6,
    hover_data=["Sub-Category", "Product Name"], title="Discount vs Profit (each dot = one order line)",
)
fig_scatter.update_xaxes(tickformat=".0%")
right.plotly_chart(fig_scatter, width="stretch")

fig_tree = px.treemap(
    filtered, path=["Category", "Sub-Category"], values="Sales", color="Profit",
    color_continuous_scale="RdYlGn", color_continuous_midpoint=0,
    title="Drill-down: click a Category to explore its Sub-Categories (size = Sales, colour = Profit)",
)
st.plotly_chart(fig_tree, width="stretch")

# ---------------- Download ----------------
st.download_button(
    "⬇️ Download filtered data (CSV)",
    data=filtered.drop(columns=["Month"]).to_csv(index=False).encode("utf-8"),
    file_name="superstore_filtered.csv",
    mime="text/csv",
)
