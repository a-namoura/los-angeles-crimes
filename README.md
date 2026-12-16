# Analyzing Crime in Los Angeles

An exploratory data analysis project that uses **Python, pandas, NumPy, Matplotlib, and Seaborn** to investigate crime patterns in Los Angeles.

Completed as part of DataCamp's **Analyzing Crime in Los Angeles** project.

## Project Overview

The analysis explores crime occurrence times, geographic areas, and victim ages. It answers three main questions:

1. Which hour has the highest frequency of crimes?
2. Which area has the largest frequency of night crimes, between **10pm and 3:59am**?
3. How many crimes were recorded against victims in each of seven age groups?

It also creates a bar chart showing the frequency of crimes by hour.

## Tools and Libraries

- **Python 3** — programming language
- **pandas** — loading, filtering, grouping, and analyzing data
- **NumPy** — defining the open-ended age interval
- **Matplotlib** — chart formatting and display
- **Seaborn** — visualizing hourly crime frequencies

## Dataset

The script reads a modified version of publicly available Los Angeles crime data, provided by DataCamp:

```python
crimes = pd.read_csv("crimes.csv", dtype={"TIME OCC": str})
```

**Important:** The CSV is not included in this repository. Obtain `crimes.csv` from the original DataCamp project environment (or provide a compatible CSV) and place it beside `los_angeles_crimes.py`.

The analysis expects these columns:

| Column | Description |
| --- | --- |
| `TIME OCC` | Time of occurrence in four-digit military time |
| `AREA NAME` | LAPD geographic area or patrol division |
| `Vict Age` | Recorded victim age in years |

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/a-namoura/los-angeles-crimes.git
cd los-angeles-crimes
```

### 2. Install Dependencies

```bash
python3 -m pip install pandas numpy matplotlib seaborn
```

On Windows, substitute `python` for `python3` if needed.

### 3. Add the Dataset

```text
los-angeles-crimes/
├── README.md
├── los_angeles_crimes.py
└── crimes.csv   # Required locally; not included in this repository
```

### 4. Run the Analysis

```bash
python3 los_angeles_crimes.py
```

The script prints the three requested results and displays a chart.

## Analysis Workflow

### 1. Identify the Peak Crime Hour

The first two characters of the occurrence time are converted into an integer hour:

```python
crimes["Hour"] = crimes["TIME OCC"].str[:2].astype(int)
peak_crime_hour = int(crimes["Hour"].value_counts().idxmax())
```

Each hour represents a full 60-minute interval. For example, 11 represents 11:00–11:59.

### 2. Identify the Peak Night Crime Location

Night crimes are selected using an OR condition because the time interval crosses midnight:

```python
night_crimes = crimes[(crimes["Hour"] >= 22) | (crimes["Hour"] < 4)]
peak_night_crime_location = str(night_crimes["AREA NAME"].value_counts().idxmax())
```

### 3. Analyze Victim Age Groups

The program uses `pd.cut()` to group recorded ages into `0-17`, `18-25`, `26-34`, `35-44`, `45-54`, `55-64`, and `65+`. The resulting counts are stored in the pandas Series `victim_ages`.

### 4. Visualize Crime Frequencies

The bar chart uses:

- **X-axis:** hour of the day
- **Y-axis:** number of recorded crimes
- **Data:** all crime records in the supplied dataset

The chart is titled **Frequency of Crimes by Hour** and is displayed using `plt.show()`.

## Viewing the Results

The script prints `peak_crime_hour`, `peak_night_crime_location`, and `victim_ages`. Actual results depend on the supplied dataset. No fixed numerical findings are claimed because the full dataset is not included or verified.

## Repository Contents

| File | Description |
| --- | --- |
| [`los_angeles_crimes.py`](los_angeles_crimes.py) | Crime time analysis, night crime filtering, victim age grouping, and visualization. |
| `README.md` | Project overview, setup, and analysis documentation. |
| `crimes.csv` (required locally) | Input dataset expected by the script; not tracked in this repository. |

## Scope and Limitations

This is a focused educational analysis rather than a complete crime analytics application.

- The input CSV must have the expected columns and compatible data types, including valid four-digit occurrence times.
- Negative and missing victim ages are excluded from the age counts. Recorded age zero is included in the youngest group and may represent unknown ages rather than infants.
- Counts reflect recorded incidents, not population-adjusted crime rates or causal relationships.
- The chart is shown interactively and is not automatically exported.
- The project does not include the full dataset or automated tests.

## Acknowledgment

Based on the **Analyzing Crime in Los Angeles** project from [DataCamp](https://www.datacamp.com/), using a modified dataset originally sourced from [Los Angeles Open Data](https://data.lacity.org/). This repository contains the author's Python analysis and is not an official LAPD project.
