# 🌿 KERALA ENVIRONMENTAL MONITOR

[🌐 Live Dashboard](https://kerala-environment-monitor.streamlit.app)

Explore the publicly deployed Kerala Environmental Monitor dashboard.

### Turning Environmental Data Into Accessible Insights

<p align="center">
  An independent student-led project exploring how data analytics and technology can improve access to environmental information across Kerala, India.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Plotly-Visualization-3F4F75?style=for-the-badge&logo=plotly&logoColor=white" />
</p>

<p align="center">
  <a href="https://github.com/Itzdelux/kerala-environment-monitor">
    <img src="https://img.shields.io/badge/PROJECT-OPEN%20SOURCE-10B981?style=flat-square" />
  </a>
  <img src="https://img.shields.io/badge/STATUS-ACTIVE%20DEVELOPMENT-22C55E?style=flat-square" />
  <img src="https://img.shields.io/badge/FOCUS-ENVIRONMENTAL%20DATA-0EA5E9?style=flat-square" />
</p>

---

## 🌍 ABOUT THE PROJECT

Kerala experiences significant seasonal rainfall variation, making accessible environmental information important for understanding regional patterns.

**Kerala Environmental Monitor** is an independent student project that transforms publicly available environmental datasets into interactive visualisations.

The project currently focuses on district-wise rainfall analysis, allowing users to explore rainfall patterns, compare actual and normal rainfall, and examine variations across Kerala's 14 districts.

The broader vision is to develop an accessible environmental information platform that brings together verified datasets and meaningful visual analysis.

---

## 📊 PROJECT AT A GLANCE

| Indicator | Current Status |
|:---|:---|
| Geographic Coverage | Kerala, India |
| Districts Analysed | **14** |
| Kerala Dataset Records | **1,694** |
| Observations per District | **121** |
| Duplicate District-Date Records | **0** |
| Missing Key Field Values | **0** |
| Current Analysis | District-wise rainfall |
| Data Source | National Water Data Portal |

---

## 🚀 KEY FEATURES

### 🌧️ Rainfall Intelligence
- Daily actual rainfall visualisation.
- Actual versus normal rainfall comparison.
- Monthly rainfall analysis.
- District-wise rainfall comparisons.
- Rainfall departure and anomaly analysis.

### 📍 Interactive Exploration
- District selection and filtering.
- Custom date-range selection.
- Interactive Plotly visualisations.
- Raw dataset exploration.

### 🧹 Data Processing and Validation
- District name standardisation.
- Date and numerical data cleaning.
- Duplicate record checks.
- Missing-value analysis.
- Negative rainfall value checks.
- District-date consistency validation.

---

## 🖥️ DASHBOARD PREVIEW

### 1. Environmental Overview

<p align="center">
  <img src="assets/EnvironmentOverview.png" width="100%" alt="Environmental dashboard overview" />
</p>

### 2. Rainfall Analysis

<p align="center">
  <img src="assets/RainfallAnalysis.png" width="100%" alt="Daily and monthly rainfall analysis" />
</p>

### 3. District Comparison

<p align="center">
  <img src="assets/DistrictComparison.png" width="100%" alt="District-wise rainfall comparison" />
</p>

<p align="center">
  <i>Interactive environmental data visualisations developed using Streamlit and Plotly.</i>
</p>

## 🛠️ TECHNOLOGY STACK

| Technology | Application |
|:---|:---|
| **Python** | Core programming language |
| **Pandas** | Data cleaning, processing and analysis |
| **Streamlit** | Interactive dashboard development |
| **Plotly** | Interactive charts and visualisations |
| **Git & GitHub** | Version control and project management |

---

## 📂 DATA SOURCE AND COVERAGE

The current implementation uses district-wise daily rainfall observations obtained from the **National Water Data Portal (NWDP)**.

**Source Dataset:**

[District-wise Daily IMD Rainfall Data](https://nwdp.nwic.gov.in/dataset/9380580f-9bf0-4708-9773-0cea3cbc595a/resource/8752174f-1d17-4aaf-8058-2eb396f50157/download/rainfall_districtwise_daily_imd.csv)

### Dataset Information

| Property | Details |
|:---|:---|
| Source | National Water Data Portal |
| Dataset Type | Daily district-wise rainfall |
| Geographic Scope | Kerala |
| Start Date | 19 August 2026 |
| End Date | 18 December 2026 |
| Selected Records | 1,694 |
| Districts | 14 |

**Important:** This project currently uses a downloaded dataset rather than a live data feed. The available observation period does not represent a complete calendar year.

---

## 🔬 DATA VALIDATION

Before integration into the dashboard, the dataset underwent a validation and cleaning process.

### Validation Results

| Validation Check | Result |
|:---|:---:|
| Original Dataset Rows | 88,019 |
| Kerala Records Selected | 1,694 |
| Standardised Districts | 14 |
| Records per District | 121 |
| Duplicate District-Date Records | 0 |
| Missing Key Field Values | 0 |
| Negative Rainfall Values | 0 |
| Missing Calendar Dates | 1 |

### Data Quality Notes

- All 14 Kerala districts were standardised to consistent names.
- Each district contains 121 observations.
- No duplicate district-date combinations were identified.
- No missing values were found in the key analytical fields.
- 31 October 2026 has no observations across the districts.

The missing calendar date is retained as a data limitation rather than being artificially filled.

---

## 📈 METHODOLOGY

The dashboard uses an exploratory data analysis approach.

### 1. Data Acquisition
Rainfall observations are obtained from the National Water Data Portal.

### 2. Data Cleaning
The dataset is filtered for Kerala, district names are standardised, dates are parsed, and rainfall fields are converted into numerical values.

### 3. Data Validation
Records are checked for missing values, duplicates, invalid rainfall values, and district-date consistency.

### 4. Data Analysis
Actual rainfall is compared against normal rainfall across selected dates and districts.

### 5. Visualisation
Interactive charts are generated using Plotly and presented through Streamlit.

### Analytical Considerations

Rainfall departure is calculated by comparing accumulated actual rainfall against accumulated normal rainfall over the selected observations.

District-level comparisons are exploratory and should not be interpreted as area-weighted estimates of statewide rainfall.

---

## ⚙️ INSTALLATION AND SETUP

Want to run the project locally?

### Prerequisites
- Python 3.10 or later.
- Git.
- A downloaded copy of the rainfall dataset.

### Step 1 — Clone the repository

```bash
git clone https://github.com/Itzdelux/kerala-environment-monitor.git
```

### Step 2 — Navigate to the project directory

```bash
cd kerala-environment-monitor
```

### Step 3 — Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4 — Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5 — Add the dataset

Create a `data` directory in the project root and place the downloaded CSV inside it.

The expected structure is:

```text
kerala-environment-monitor/
│
├── .streamlit/
│   └── config.toml
│
├── data/
│   └── rainfall_districtwise_daily_imd.csv
│
├── app.py
├── validate_data.py
├── requirements.txt
├── README.md
└── .gitignore
```

### Step 6 — Launch the dashboard

```bash
streamlit run app.py
```

The dashboard should open in your browser.

---

## 🗺️ DEVELOPMENT ROADMAP

The project is being developed incrementally, with an emphasis on data reliability, accessibility, and meaningful environmental analysis.

| Feature | Status |
|:---|:---:|
| Initial dashboard development | ✅ |
| Rainfall dataset integration | ✅ |
| Dataset validation and cleaning | ✅ |
| Daily rainfall analysis | ✅ |
| Monthly rainfall comparisons | ✅ |
| District-level comparisons | ✅ |
| Rainfall anomaly analysis | ✅ |
| Dashboard visual refinement | ✅ |
| Expanded historical datasets | 🔄 |
| Air quality data integration | 🔜 |
| Water quality information | 🔜 |
| Geographic visualisation | 🔜 |
| Public deployment | 🔜 |

---

## ⚠️ LIMITATIONS AND TRANSPARENCY

This project is currently an exploratory prototype.

- Data is downloaded and processed locally; it is not updated automatically.
- Available rainfall coverage is limited to 19 August – 18 December 2026.
- 31 October 2026 has no observations across the 14 districts.
- District-level measurements require further methodological validation.
- The analysis does not establish environmental causation or predict future rainfall.
- Air quality and water quality datasets have not yet been integrated.

The project aims to expand its analytical capabilities as additional verified environmental datasets become available.

---

## 🎯 PROJECT VISION

The long-term vision is to develop a unified environmental information platform for Kerala.

By combining reliable public datasets, data processing, and accessible visualisation, the project aims to make environmental information easier to explore and understand.

Potential future applications include:

- Regional environmental monitoring.
- Historical rainfall pattern analysis.
- Air and water quality exploration.
- Geographic comparisons.
- Improved environmental data accessibility.

---

## 👨‍💻 AUTHOR

Developed independently as a student-led technology and environmental data initiative.

**Project Repository:**  
[github.com/Itzdelux/kerala-environment-monitor](https://github.com/Itzdelux/kerala-environment-monitor)

---

<p align="center">
  <b>🌱 Building towards a more data-informed understanding of Kerala's environment.</b>
</p>

<p align="center">
  <sub>Built with Python • Pandas • Streamlit • Plotly</sub>
</p>