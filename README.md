# Analysing Crime in Los Angeles

A Python data analysis project I completed on DataCamp to explore when and where crimes are recorded in Los Angeles, along with the ages of victims.

## What I explored

- The hour of the day with the most recorded crimes.
- The LAPD area with the most crimes between 10 PM and 3:59 AM.
- The number of crimes by victim age group.

I used pandas to extract hours from the occurrence times, filter nighttime records and group victim ages with `pd.cut()`. The script uses NumPy for the open-ended age interval and Seaborn and Matplotlib to plot hourly crime counts.

## Running the project

Clone the repository and install the dependencies:

```bash
git clone https://github.com/a-namoura/los-angeles-crimes.git
cd los-angeles-crimes
python -m pip install pandas numpy matplotlib seaborn
```

Download `crimes.csv` from the original DataCamp project and place it next to `los_angeles_crimes.py`. The dataset is not included here.

```bash
python los_angeles_crimes.py
```

The script prints the results and displays a chart of crime frequency by hour. Age counts use the recorded values; age zero may indicate an unknown age rather than an infant.

Based on [DataCamp](https://www.datacamp.com/)'s Analyzing Crime in Los Angeles project, using a modified dataset from [Los Angeles Open Data](https://data.lacity.org/).
