import pandas as pd
from sklearn.ensemble import IsolationForest

df = pd.read_csv("data/enhanced_expenses.csv")

model = IsolationForest(contamination=0.05)
df["Anomaly"] = model.fit_predict(df[["Amount"]])

anomalies = df[df["Anomaly"] == -1]

anomalies.to_csv("outputs/anomalies.csv")

print("🚨 Anomalies detected:", len(anomalies))