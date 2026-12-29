
import streamlit as st
import pandas as pd
import plotly.express as px
import os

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
# CUSTOM ENVIRONMENTAL INTELLIGENCE THEME
# --------------------------------------------------

st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: #0B1220;
    color: #E5E7EB;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #111C2E;
    border-right: 1px solid #243449;
}

/* Main headings */
h1, h2, h3 {
    color: #F8FAFC !important;
    font-weight: 700 !important;
}

/* Paragraphs and captions */
p, label {
    color: #CBD5E1;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background-color: #111C2E;
    border: 1px solid #243449;
    padding: 20px;
    border-radius: 12px;
}

/* Metric values */
div[data-testid="stMetricValue"] {
    color: #34D399 !important;
    font-weight: 700;
}

div[data-testid="stMetricValue"] > div {
    color: #34D399 !important;
}

/* Metric labels */
div[data-testid="stMetricLabel"] {
    color: #94A3B8;
}

/* Buttons */
.stButton > button {
    background-color: #10B981;
    color: #07111F;
    border: none;
    border-radius: 8px;
    font-weight: 600;
}

/* Button hover */
.stButton > button:hover {
    background-color: #34D399;
    color: #07111F;
    border: none;
}

/* Dividers */
hr {
    border-color: #243449;
}

/* Dataframes */
div[data-testid="stDataFrame"] {
    border: 1px solid #243449;
    border-radius: 10px;
    overflow: hidden;
}

/* Expanders */
div[data-testid="stExpander"] {
    background-color: #111C2E;
    border: 1px solid #243449;
    border-radius: 10px;
}
/* Make metric values emerald green */
div[data-testid="stMetricValue"] > div {
    color: #34D399 !important;
}

/* Improve section spacing */
div[data-testid="stVerticalBlock"] {
    gap: 1rem;
}


</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# LOAD AND CLEAN DATA
# --------------------------------------------------


@st.cache_data(show_spinner="Loading Kerala rainfall data...")
def load_data():

    DATA_URL = "https://nwdp.nwic.gov.in/dataset/9380580f-9bf0-4708-9773-0cea3cbc595a/resource/8752174f-1d17-4aaf-8058-2eb396f50157/download/rainfall_districtwise_daily_imd.csv"

    # Load local dataset if available; otherwise download it
    if os.path.exists(DATA_PATH):
        df = pd.read_csv(DATA_PATH)
    else:
        df = pd.read_csv(DATA_URL)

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


# Load data and handle download errors
try:
    df = load_data()
except Exception as e:
    st.error("Unable to load the rainfall dataset.")
    st.info(
        "Please check your internet connection or "
        "the availability of the National Water Data Portal."
    )
    st.caption(f"Technical details: {e}")
    st.stop()

# --------------------------------------------------
# DASHBOARD HEADER
# --------------------------------------------------

st.title("🌿 KERALA ENVIRONMENTAL MONITOR")

st.markdown(
    """
    **Environmental Data Intelligence Platform**

    Exploring district-wise rainfall patterns across Kerala
    using publicly available India Meteorological Department data.
    """
)

st.caption(
    "DATA COVERAGE: 19 AUGUST 2026 — 18 DECEMBER 2026"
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
    template="plotly_dark",
    paper_bgcolor="#0B1220",
    plot_bgcolor="#111C2E",
    font=dict(
        family="Arial",
        color="#E5E7EB",
        size=12
    ),
    title_font=dict(
        color="#F8FAFC",
        size=18
    ),
    legend=dict(
        bgcolor="rgba(0,0,0,0)"
    ),
    margin=dict(
        l=40,
        r=30,
        t=60,
        b=40
    )
)

# Custom rainfall line colours

fig.update_traces(
    selector=dict(name="Daily Actual"),
    line=dict(
        color="#34D399",
        width=3
    )
)

fig.update_traces(
    selector=dict(name="Daily Normal"),
    line=dict(
        color="#60A5FA",
        width=2
    )
)


st.plotly_chart(
    fig,
    use_container_width=True,
    theme="streamlit",
    config={"displayModeBar": True}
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

monthly_fig.update_layout(
    template="plotly_dark",
    paper_bgcolor="#0B1220",
    plot_bgcolor="#111C2E",
    font=dict(
        family="Arial",
        color="#E5E7EB",
        size=12
    ),
    title_font=dict(
        color="#F8FAFC",
        size=18
    ),
    margin=dict(l=40, r=30, t=60, b=40)
)

# Custom monthly rainfall colours

monthly_fig.update_traces(
    selector=dict(name="Daily Actual"),
    marker_color="#34D399"
)

monthly_fig.update_traces(
    selector=dict(name="Daily Normal"),
    marker_color="#60A5FA"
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

    # District comparison chart styling

    bar_fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0B1220",
        plot_bgcolor="#111C2E",
        font=dict(
            family="Arial",
            color="#E5E7EB",
            size=12
        ),
        title_font=dict(
            color="#F8FAFC",
            size=18
        ),
        margin=dict(
            l=40,
            r=30,
            t=60,
            b=40
        )
    )

    bar_fig.update_traces(
        selector=dict(name="Daily Actual"),
        marker_color="#34D399"
    )

    bar_fig.update_traces(
        selector=dict(name="Daily Normal"),
        marker_color="#60A5FA"
    )

    st.plotly_chart(
        bar_fig,
        use_container_width=True,
        theme="streamlit"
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

    # Anomaly chart styling

    anomaly_fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0B1220",
        plot_bgcolor="#111C2E",
        font=dict(
            family="Arial",
            color="#E5E7EB",
            size=12
        ),
        title_font=dict(
            color="#F8FAFC",
            size=18
        ),
        margin=dict(
            l=40,
            r=30,
            t=60,
            b=40
        )
    )

    anomaly_fig.update_traces(
        marker=dict(
            colorscale=[
                [0, "#F87171"],
                [0.5, "#94A3B8"],
                [1, "#34D399"]
            ],
            color=anomaly_data["Departure (%)"],
            colorbar=dict(
                title="Departure (%)"
            )
        )
    )

    st.plotly_chart(
        anomaly_fig,
        use_container_width=True,
        theme="streamlit"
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
