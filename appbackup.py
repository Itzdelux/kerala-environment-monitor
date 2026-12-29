
import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Kerala Environmental Monitor",
    page_icon="🌱",
    layout="wide"
)

DATA_PATH = "data/rainfall_districtwise_daily_imd.csv"


# --------------------------------------------------
# LOAD AND CLEAN DATA
# --------------------------------------------------

@st.cache_data
def load_data():

    df = pd.read_csv(DATA_PATH)

    # Clean column names and text fields
    df.columns = df.columns.str.strip()

    df["State"] = (
        df["State"].astype(str).str.strip().str.upper()
    )

    df["District"] = (
        df["District"].astype(str).str.strip().str.upper()
    )

    # Standardise district names
    district_name_map = {
        "KASARGOD": "KASARAGOD",
        "KOTTYAM": "KOTTAYAM",
        "KOZIKOD": "KOZHIKODE",
        "PATTANAMITTIA": "PATHANAMTHITTA",
        "THIRUVANANTHPURAM": "THIRUVANANTHAPURAM",
        "TRISHUR": "THRISSUR"
    }

    df["District"] = df["District"].replace(
        district_name_map
    )

    # Keep Kerala records only
    df = df[df["State"] == "KERALA"].copy()

    # Convert data types
    df["Date"] = pd.to_datetime(
        df["Date"], errors="coerce"
    )

    df["Daily Actual"] = pd.to_numeric(
        df["Daily Actual"], errors="coerce"
    )

    df["Daily Normal"] = pd.to_numeric(
        df["Daily Normal"], errors="coerce"
    )

    # Remove invalid records
    df = df.dropna(
        subset=[
            "Date",
            "District",
            "Daily Actual",
            "Daily Normal"
        ]
    )

    return df


df = load_data()


# --------------------------------------------------
# DASHBOARD HEADER
# --------------------------------------------------

st.title("🌱 Kerala Environmental Monitor")

st.markdown(
    """
    An independent student project exploring
    environmental data across Kerala through
    interactive data analysis and visualisation.
    """
)

st.caption(
    "Data source: India Meteorological Department (IMD) "
    "| National Water Data Portal"
)

st.divider()


# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("Dashboard Filters")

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


# --------------------------------------------------
# OVERVIEW METRICS
# --------------------------------------------------

st.subheader("📍 Rainfall Overview")

district_count = filtered["District"].nunique()

average_actual = filtered["Daily Actual"].mean()
average_normal = filtered["Daily Normal"].mean()

total_actual = filtered["Daily Actual"].sum()
total_normal = filtered["Daily Normal"].sum()

if total_normal != 0:
    rainfall_departure = (
        (total_actual - total_normal) / total_normal
    ) * 100
else:
    rainfall_departure = None

col1, col2, col3 = st.columns(3)

col1.metric(
    "Districts Represented",
    district_count
)

col2.metric(
    "Average Daily Rainfall",
    f"{average_actual:.2f} mm"
)

if rainfall_departure is not None:
    col3.metric(
        "Rainfall Departure",
        f"{rainfall_departure:+.2f}%",
        help="Percentage difference between recorded and normal rainfall totals."
    )
else:
    col3.metric(
        "Rainfall Departure",
        "Unavailable"
    )

st.caption(
    "Average rainfall is calculated across available "
    "district-day records. Departure compares the sum "
    "of actual and normal readings over those records."
)

st.divider()


# --------------------------------------------------
# DAILY RAINFALL ANALYSIS
# --------------------------------------------------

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
    title="Average Daily Rainfall: Actual vs Normal"
)

fig.update_layout(
    hovermode="x unified",
    legend_title="Measurement"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# --------------------------------------------------
# MONTHLY RAINFALL ANALYSIS
# --------------------------------------------------

st.subheader("📅 Monthly Rainfall Trends")

monthly = filtered.copy()

monthly["Month"] = (
    monthly["Date"].dt.to_period("M").astype(str)
)

monthly_data = (
    monthly.groupby("Month", as_index=False)
    [["Daily Actual", "Daily Normal"]]
    .mean()
)

monthly_fig = px.bar(
    monthly_data,
    x="Month",
    y=["Daily Actual", "Daily Normal"],
    barmode="group",
    labels={
        "value": "Average Daily Rainfall (mm)",
        "Month": "Month",
        "variable": "Measurement"
    },
    title="Monthly Average Daily Rainfall"
)

st.plotly_chart(
    monthly_fig,
    use_container_width=True
)


# --------------------------------------------------
# DISTRICT COMPARISON
# --------------------------------------------------

st.subheader("📊 District Rainfall Comparison")

if selected_district == "All Kerala":

    district_data = (
        filtered.groupby("District", as_index=False)
        [["Daily Actual", "Daily Normal"]]
        .mean()
        .sort_values("Daily Actual", ascending=False)
    )

    bar_fig = px.bar(
        district_data,
        x="District",
        y=["Daily Actual", "Daily Normal"],
        barmode="group",
        labels={
            "value": "Average Daily Rainfall (mm)",
            "District": "District",
            "variable": "Measurement"
        },
        title="Average Daily Rainfall by District"
    )

    st.plotly_chart(
        bar_fig,
        use_container_width=True
    )

else:
    st.info(
        "Select 'All Kerala' to compare rainfall "
        "across districts."
    )

# --------------------------------------------------
# RAINFALL ANOMALY ANALYSIS
# --------------------------------------------------

st.subheader("🌦️ Rainfall Anomaly Analysis")

st.write(
    "Compare recorded rainfall against normal rainfall "
    "to identify unusually wet or dry districts."
)

anomaly_data = (
    filtered.groupby("District", as_index=False)
    [["Daily Actual", "Daily Normal"]]
    .sum()
)

anomaly_data["Departure (%)"] = (
    (
        anomaly_data["Daily Actual"]
        - anomaly_data["Daily Normal"]
    )
    / anomaly_data["Daily Normal"].replace(0, float("nan"))
) * 100

anomaly_data = anomaly_data.dropna(
    subset=["Departure (%)"]
)

anomaly_data = anomaly_data.sort_values(
    "Departure (%)",
    ascending=True
)

if not anomaly_data.empty:

    anomaly_fig = px.bar(
        anomaly_data,
        x="District",
        y="Departure (%)",
        color="Departure (%)",
        color_continuous_midpoint=0,
        labels={
            "District": "District",
            "Departure (%)": "Rainfall Departure (%)"
        },
        title="Rainfall Departure from Normal by District"
    )

    anomaly_fig.add_hline(
        y=0,
        line_dash="dash",
        line_color="gray"
    )

    st.plotly_chart(
        anomaly_fig,
        use_container_width=True
    )

    wettest = anomaly_data.iloc[-1]
    driest = anomaly_data.iloc[0]

    col1, col2 = st.columns(2)

    col1.metric(
        "Highest Positive Departure",
        f"{wettest['Departure (%)']:+.2f}%",
        help=f"District: {wettest['District']}"
    )

    col2.metric(
        "Highest Negative Departure",
        f"{driest['Departure (%)']:+.2f}%",
        help=f"District: {driest['District']}"
    )

    st.caption(
        "Departure is calculated using the cumulative actual "
        "and normal rainfall readings for each district "
        "within the selected date range."
    )

else:
    st.info(
        "Rainfall anomaly analysis is unavailable "
        "for the selected records."
    )


# --------------------------------------------------
# DATA TABLE
# --------------------------------------------------

with st.expander("🔎 View Underlying Rainfall Records"):

    st.write(
        f"Displaying {len(filtered):,} records."
    )

    st.dataframe(
        filtered,
        use_container_width=True
    )


# --------------------------------------------------
# DATA TRANSPARENCY
# --------------------------------------------------

st.divider()

st.subheader("ℹ️ About This Project")

st.markdown(
    """
    **Kerala Environmental Monitor** is an independent
    student-developed prototype.

    - Data source: IMD dataset via the National Water Data Portal.
    - Geographic coverage: Kerala districts represented in the dataset.
    - Metrics: Daily actual rainfall and normal rainfall.
    - Analysis: Daily trends, monthly averages and district comparisons.

    **Limitations**

    - This dashboard uses a downloaded dataset, not live data.
    - Results depend on the availability and completeness of source records.
    - District averages are not area-weighted statewide rainfall estimates.
    - The available date range does not necessarily represent a complete year.
    """
)

st.caption(
    "Independent student prototype | "
    "Built using Python, Pandas, Streamlit and Plotly."
)
