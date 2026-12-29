
import pandas as pd

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

DATA_PATH = "data/rainfall_districtwise_daily_imd.csv"

district_name_map = {
    "KASARGOD": "KASARAGOD",
    "KOTTYAM": "KOTTAYAM",
    "KOZIKOD": "KOZHIKODE",
    "PATTANAMITTIA": "PATHANAMTHITTA",
    "THIRUVANANTHPURAM": "THIRUVANANTHAPURAM",
    "TRISHUR": "THRISSUR"
}

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

print("\nKERALA ENVIRONMENTAL MONITOR")
print("DATASET VALIDATION REPORT")
print("=" * 50)

df = pd.read_csv(DATA_PATH)

df.columns = df.columns.str.strip()

print(f"\nOriginal dataset rows: {len(df):,}")
print(f"Original dataset columns: {len(df.columns)}")

# --------------------------------------------------
# FILTER KERALA
# --------------------------------------------------

df["State"] = (
    df["State"].astype(str).str.strip().str.upper()
)

df = df[df["State"] == "KERALA"].copy()

print(f"\nKerala records: {len(df):,}")

# --------------------------------------------------
# STANDARDISE DISTRICT NAMES
# --------------------------------------------------

df["District"] = (
    df["District"].astype(str).str.strip().str.upper()
)

df["District"] = df["District"].replace(
    district_name_map
)

districts = sorted(df["District"].unique())

print(f"\nNumber of districts: {len(districts)}")

for district in districts:
    print(f"  - {district}")

# --------------------------------------------------
# DATE AND NUMERIC VALIDATION
# --------------------------------------------------

df["Date"] = pd.to_datetime(
    df["Date"], errors="coerce"
)

df["Daily Actual"] = pd.to_numeric(
    df["Daily Actual"], errors="coerce"
)

df["Daily Normal"] = pd.to_numeric(
    df["Daily Normal"], errors="coerce"
)

print("\nMISSING VALUES")
print("-" * 50)

columns_to_check = [
    "District",
    "Date",
    "Daily Actual",
    "Daily Normal"
]

for column in columns_to_check:
    missing = df[column].isna().sum()
    print(f"{column}: {missing:,} missing values")

# --------------------------------------------------
# DATE COVERAGE
# --------------------------------------------------

valid_dates = df["Date"].dropna()

if not valid_dates.empty:

    min_date = valid_dates.min()
    max_date = valid_dates.max()

    print("\nDATE COVERAGE")
    print("-" * 50)

    print(f"First date: {min_date.date()}")
    print(f"Last date: {max_date.date()}")

    observed_dates = sorted(valid_dates.dt.normalize().unique())

    print(f"Distinct recorded dates: {len(observed_dates)}")

    expected_dates = pd.date_range(
        min_date.normalize(),
        max_date.normalize(),
        freq="D"
    )

    missing_dates = expected_dates.difference(observed_dates)

    print(f"Calendar dates with no records: {len(missing_dates)}")

    if len(missing_dates) > 0:
        print("Examples:", list(missing_dates[:10].date))

# --------------------------------------------------
# DUPLICATE RECORD CHECK
# --------------------------------------------------

valid_pairs = df.dropna(
    subset=["District", "Date"]
)

duplicates = valid_pairs.duplicated(
    subset=["District", "Date"],
    keep=False
)

print("\nDUPLICATE DISTRICT-DATE RECORDS")
print("-" * 50)

print(f"Duplicate rows involved: {duplicates.sum():,}")

# --------------------------------------------------
# RAINFALL VALUE CHECK
# --------------------------------------------------

print("\nRAINFALL VALUE CHECK")
print("-" * 50)

negative_actual = (df["Daily Actual"] < 0).sum()
negative_normal = (df["Daily Normal"] < 0).sum()

print(f"Negative actual rainfall values: {negative_actual}")
print(f"Negative normal rainfall values: {negative_normal}")

print("\nActual rainfall summary:")
print(df["Daily Actual"].describe())

print("\nNormal rainfall summary:")
print(df["Daily Normal"].describe())

# --------------------------------------------------
# DISTRICT RECORD COVERAGE
# --------------------------------------------------

print("\nRECORDS PER DISTRICT")
print("-" * 50)

print(
    df.groupby("District")["Date"]
    .count()
    .sort_values(ascending=False)
    .to_string()
)

# --------------------------------------------------
# MISSING DISTRICT-DATE COMBINATIONS
# --------------------------------------------------

print("\nDISTRICT-DATE COVERAGE")
print("-" * 50)

date_values = sorted(valid_pairs["Date"].unique())

expected_combinations = len(districts) * len(date_values)

actual_combinations = valid_pairs[
    ["District", "Date"]
].drop_duplicates().shape[0]

missing_combinations = (
    expected_combinations - actual_combinations
)

print(f"Expected district-date combinations: {expected_combinations:,}")
print(f"Observed unique combinations: {actual_combinations:,}")
print(f"Unobserved combinations: {missing_combinations:,}")

print("\nVALIDATION COMPLETE")
print("=" * 50)
