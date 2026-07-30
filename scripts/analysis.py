import pandas as pd
import matplotlib.pyplot as plt
import os


# Load cleaned data
df = pd.read_csv("../data/clean_trials.csv")


print("Dataset Overview")
print("----------------")
print(df.head())

print("\nTotal Trials:", len(df))


# Create images folder
os.makedirs("../images", exist_ok=True)


# -----------------------------------
# 1. Trials by Year
# -----------------------------------

year_count = df["Year"].value_counts().sort_index()

print("\nTrials by Year:")
print(year_count)


plt.figure(figsize=(8,5))
year_count.plot(kind="line", marker="o")

plt.title("Oncology Clinical Trials Over Years")
plt.xlabel("Year")
plt.ylabel("Number of Trials")

plt.savefig("../images/trials_by_year.png")

plt.close()


# -----------------------------------
# 2. Top Sponsors
# -----------------------------------

top_sponsors = (
    df["Sponsor"]
    .value_counts()
    .head(10)
)


print("\nTop 10 Sponsors:")
print(top_sponsors)


plt.figure(figsize=(8,5))

top_sponsors.plot(
    kind="bar"
)

plt.title("Top 10 Oncology Trial Sponsors")
plt.xlabel("Sponsor")
plt.ylabel("Number of Trials")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("../images/top_sponsors.png")

plt.close()


# -----------------------------------
# 3. Top Countries
# -----------------------------------

top_countries = (
    df["Country"]
    .value_counts()
    .head(10)
)


print("\nTop Countries:")
print(top_countries)


# -----------------------------------
# 4. Phase Distribution
# -----------------------------------

phase_count = df["Phase"].value_counts()

print("\nPhase Distribution:")
print(phase_count)


print("\nAnalysis Completed Successfully!")