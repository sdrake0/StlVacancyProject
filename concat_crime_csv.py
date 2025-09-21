import pandas as pd

files = [
    "August2025.csv",
    "July2025.csv",
    "June2025.csv",
    "May2025.csv",
    "April2025.csv",
    "March2025.csv",
    "February2025.csv",
    "January2025.csv",
    "December2024.csv",
    "November2024.csv",
    "October2024.csv",
    "September2024.csv",
]

dfs = [pd.read_csv(f) for f in files]
combined = pd.concat(dfs, ignore_index=True)
combined.to_csv("crimelast12.csv", index=False)