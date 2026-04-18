import pandas as pd
import numpy as np

# Set seed for reproducibility
np.random.seed(42)

# Generate date range
dates = pd.date_range(start="2024-01-01", end="2024-06-30")

# Categories (Real-world based)
categories = ["Food", "Rent", "Travel", "Shopping", "Bills", "Entertainment", "Healthcare"]

# Payment methods
payment_methods = ["Cash", "Card", "UPI", "Net Banking"]

# Number of records
num_records = 500

# Generate data
data = pd.DataFrame({
    "Date": np.random.choice(dates, num_records),
    "Category": np.random.choice(categories, num_records),
    "Amount": np.random.randint(100, 10000, num_records),
    "Payment_Method": np.random.choice(payment_methods, num_records)
})

# Add realistic pattern (Rent higher amount)
data.loc[data["Category"] == "Rent", "Amount"] = np.random.randint(8000, 20000, size=len(data[data["Category"] == "Rent"]))

# Add realistic pattern (Food medium range)
data.loc[data["Category"] == "Food", "Amount"] = np.random.randint(100, 1000, size=len(data[data["Category"] == "Food"]))

# Sort by date
data = data.sort_values(by="Date")

# Save dataset
data.to_csv("data/expenses.csv", index=False)

print("✅ Synthetic dataset created successfully!")
print(data.head())