import pandas as pd
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
import os

# Load cleaned data
df = pd.read_csv("../data/clean_trials.csv")

# Remove rows where year is missing (0)
df = df[df["Year"] != 0]

# Count trials per year
yearly_trials = df.groupby("Year").size().reset_index(name="Trials")

print(yearly_trials)

# Prepare data
X = yearly_trials[["Year"]]
y = yearly_trials["Trials"]

# Train model
model = LinearRegression()
model.fit(X, y)

# Predict next two years
last_year = int(yearly_trials["Year"].max())

future_years = pd.DataFrame({
    "Year": [last_year + 1, last_year + 2]
})

predictions = model.predict(future_years)

forecast = future_years.copy()
forecast["Predicted Trials"] = predictions.round().astype(int)

print("\nForecast:")
print(forecast)

# Plot
plt.figure(figsize=(8,5))
plt.plot(yearly_trials["Year"], yearly_trials["Trials"], marker="o", label="Historical")
plt.plot(forecast["Year"], forecast["Predicted Trials"], marker="o", linestyle="--", label="Forecast")

plt.title("Oncology Trial Forecast")
plt.xlabel("Year")
plt.ylabel("Number of Trials")
plt.legend()

os.makedirs("../images", exist_ok=True)
plt.savefig("../images/trial_forecast.png")
plt.show()