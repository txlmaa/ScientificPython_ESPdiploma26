# ============================================================
# Author: Telma Contreras
# Exercise 1: Give students in the example.csv file a bonus of 5 for all the courses. 
# Find a way to replace all the values that are now greater than 30 by 30.
# Save the new data to a file. Make a plot with histograms for every course in the example file.
# ============================================================


import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("example.csv", index_col=0)

df = df + 5

df[df > 30] = 30

df.to_csv("example_bonus.csv")

for course in df.columns:
    plt.figure(figsize=(6, 4))
    df[course].plot(kind="hist", bins=10, color="hotpink",
                    edgecolor="black")

    plt.xlabel("Grade")
    plt.ylabel("Number of students")
    plt.title("Grades after bonus: " + course)
    plt.tight_layout()

plt.show()
