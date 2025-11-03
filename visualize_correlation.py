import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("correlated_events.csv")

# Basic summary
summary = df.groupby("Date")[["PowerShellMatches", "SecurityMatches"]].sum()

# Plot
summary.plot(kind="bar", figsize=(10,5))
plt.title("Windows Event Correlation – PowerShell vs Security")
plt.xlabel("Date")
plt.ylabel("Event Matches")
plt.tight_layout()
plt.savefig("correlation_chart.png")
print("✅ Chart saved as correlation_chart.png")
