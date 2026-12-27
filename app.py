
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Kerala Environmental Monitor",
    page_icon="🌱",
    layout="wide"
)

DATA_PATH = "data/rainfall_districtwise_daily_imd.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)

    df["State"] = df["State"].astype(str).str.strip().str.upper()
    df = df[df["State"] == "KERALA"].copy()

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Daily Actual"] = pd.to_numeric(
        df["Daily Actual"], errors="coerce"
    )
    df["Daily Normal"] = pd.to_numeric(
        df["Daily Normal"], errors="coerce"
    )

    df = df.dropna(
        subset=["Date", "District", "Daily Actual", "Daily Normal"]
    )

    return df


df = load_data()

st.title("🌱 Kerala Environmental Monitor")
st.markdown(
    "An independent student project analysing "
    "environmental data across Kerala."
)

st.caption(
    "Dataset: District-wise daily rainfall | "
    "Source: IMD dataset via National Water Data Portal"
)

st.divider()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

districts = sorted(df["District"].unique())

selected_district = st.sidebar.selectbox(
    "Select District",
    ["All Kerala"] + districts
)

min_date = df["Date"].min().date()
max_date = df["Date"].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if len(date_range) != 2:
    st.warning("Please select both a start and end date.")
    st.stop()

start_date, end_date = date_range

filtered = df[
    (df["Date"].dt.date >= start_date) &
    (df["Date"].dt.date <= end_date)
].copy()

if selected_district != "All Kerala":
    filtered = filtered[
        filtered["District"] == selected_district
    ]

if filtered.empty:
    st.warning("No records found for these filters.")
    st.stop()

# Overview metrics
total_rainfall = filtered["Daily Actual"].sum()
average_rainfall = filtered["Daily Actual"].mean()
average_normal = filtered["Daily Normal"].mean()

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Recorded Rainfall",
    f"{total_rainfall:,.1f} mm"
)

col2.metric(
    "Average Daily Rainfall",
    f"{average_rainfall:.2f} mm"
)

col3.metric(
    "Average Daily Normal",
    f"{average_normal:.2f} mm"
)

st.divider()

# Daily rainfall trend
st.subheader("📈 Daily Rainfall Analysis")

daily = (
    filtered.groupby("Date", as_index=False)
    [["Daily Actual", "Daily Normal"]]
    .mean()
)

fig = px.line(
    daily,
    x="Date",
    y=["Daily Actual", "Daily Normal"],
    labels={
        "value": "Rainfall (mm)",
        "Date": "Date",
        "variable": "Measurement"
    },
    title="Actual vs Normal Daily Rainfall"
)

st.plotly_chart(fig, use_container_width=True)

# District comparison
st.subheader("📊 District Rainfall Comparison")

if selected_district == "All Kerala":
    district_data = (
        filtered.groupby("District", as_index=False)
        ["Daily Actual"].sum()
        .sort_values("Daily Actual", ascending=False)
    )

    bar_fig = px.bar(
        district_data,
        x="District",
        y="Daily Actual",
        labels={
            "District": "District",
            "Daily Actual": "Total Rainfall (mm)"
        },
        title="Recorded Rainfall by District"
    )

    st.plotly_chart(bar_fig, use_container_width=True)
else:
    st.info(
        "Select 'All Kerala' to view the district comparison."
    )

# Raw data
with st.expander("View underlying rainfall records"):
    st.dataframe(filtered, use_container_width=True)

st.divider()

st.caption(
    "Independent student prototype | "
    "Source data is not live. "
    "Rainfall values represent the downloaded dataset."
)
