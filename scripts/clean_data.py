import pandas as pd
import os


# Load raw dataset
df = pd.read_csv("../data/raw_trials.csv")


print("Original Rows:", len(df))


# Remove duplicates
df = df.drop_duplicates(
    subset=["NCT ID"]
)


# -----------------------------
# Sponsor Cleaning
# -----------------------------

df["Sponsor"] = (
    df["Sponsor"]
    .fillna("Unknown")
    .str.strip()
    .str.title()
)


# -----------------------------
# Phase Cleaning
# -----------------------------

def clean_phase(value):

    if pd.isna(value) or value == "":
        return "Unknown"

    value = value.upper()

    if "EARLY" in value:
        return "Early Phase 1"

    if "PHASE1" in value:
        return "Phase 1"

    if "PHASE2" in value:
        return "Phase 2"

    if "PHASE3" in value:
        return "Phase 3"

    if "PHASE4" in value:
        return "Phase 4"

    return "Unknown"


df["Phase"] = df["Phase"].apply(clean_phase)



# -----------------------------
# Date Cleaning
# -----------------------------

df["Start Date"] = pd.to_datetime(
    df["Start Date"],
    errors="coerce"
)


df["Study First Posted Date"] = pd.to_datetime(
    df["Study First Posted Date"],
    errors="coerce"
)


# Use Start Date first, otherwise Posted Date

df["Final Date"] = (
    df["Start Date"]
    .fillna(df["Study First Posted Date"])
)


# Extract year

df["Year"] = df["Final Date"].dt.year


# Replace missing years

df["Year"] = (
    df["Year"]
    .fillna(0)
    .astype(int)
)



# -----------------------------
# Country Cleaning
# -----------------------------

df["Country"] = (
    df["Country"]
    .fillna("Unknown")
    .str.strip()
)



# -----------------------------
# Status Cleaning
# -----------------------------

df["Status"] = (
    df["Status"]
    .fillna("Unknown")
    .str.replace("_", " ")
    .str.title()
)



# Save clean file

os.makedirs(
    "../data",
    exist_ok=True
)


df.to_csv(
    "../data/clean_trials.csv",
    index=False
)


print("\nCleaning Completed!")
print("Final Rows:", len(df))


print("\nPhase Summary:")
print(df["Phase"].value_counts())


print("\nMissing Years:")
print((df["Year"] == 0).sum())