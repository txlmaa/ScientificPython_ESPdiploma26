# ============================================================
# Author: Telma Contreras
# Exercise 2: Read and analyse vehicle data using Pandas.
# ============================================================

import pandas as pd

df = pd.read_csv("cars.csv")

df = df.drop(3, axis="rows")

df["Price"] = [8000, 6500, 7000, 6800, 7500,
               7300, 7000, 9000, 6500]

print("Average Length:", df["Length"].mean())
print("Median Price:", df["Price"].median())

expensive = df.loc[df["Price"] > 7000]

print("\nVehicles with Price greater than 7000:")
print(expensive)

df = df.sort_values(by="Price", ascending=False)

print("\nAll vehicles sorted by descending Price:")
print(df)
