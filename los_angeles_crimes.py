import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

crimes = pd.read_csv("crimes.csv", dtype={"TIME OCC": str})

# Q1: Hour with highest frequency of crimes
crimes["Hour"] = crimes["TIME OCC"].str[:2].astype(int)
peak_crime_hour = int(crimes["Hour"].value_counts().idxmax())

# Q2: Area with the largest frequency of night crimes (22:00–03:59)
night_crimes = crimes[(crimes["Hour"] >= 22) | (crimes["Hour"] < 4)]
peak_night_crime_location = str(night_crimes["AREA NAME"].value_counts().idxmax())

# Q3: Number of crimes by victim age group
bins = [0, 18, 26, 35, 45, 55, 65, np.inf]
labels = ["0-17", "18-25", "26-34", "35-44", "45-54", "55-64", "65+"]
victim_ages = pd.cut(crimes["Vict Age"], bins=bins, labels=labels,
                     right=False).value_counts().sort_index()

# Results
print("Peak crime hour:", peak_crime_hour)
print("Peak night crime location:", peak_night_crime_location)
print("\nCrimes by victim age group:")
print(victim_ages)

# Visualisation
plt.figure(figsize=(12, 6))
sns.countplot(data=crimes, x="Hour", color="steelblue")
plt.title("Frequency of Crimes by Hour")
plt.xlabel("Hour of the Day")
plt.ylabel("Number of Crimes")
plt.show()
