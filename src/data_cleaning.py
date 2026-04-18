import pandas as pd

# Load dataset
df = pd.read_csv("data/expenses.csv")

print("🔹 Original Data Info:")
print(df.info())

# -----------------------------
# Step 1: Handle Missing Values
# -----------------------------
print("\n🔹 Missing Values:")
print(df.isnull().sum())

# Drop missing values (safe for this project)
df.dropna(inplace=True)

# -----------------------------
# Step 2: Fix Data Types
# -----------------------------
df["Date"] = pd.to_datetime(df["Date"])

# -----------------------------
# Step 3: Remove Duplicates
# -----------------------------
df.drop_duplicates(inplace=True)

# -----------------------------
# Step 4: Standardize Categories
# -----------------------------
df["Category"] = df["Category"].str.strip().str.title()

# -----------------------------
# Step 5: Validate Amounts
# -----------------------------
df = df[df["Amount"] > 0]

# -----------------------------
# Step 6: Feature Engineering
# -----------------------------
df["Month"] = df["Date"].dt.month
df["Day"] = df["Date"].dt.day
df["Year"] = df["Date"].dt.year

# -----------------------------
# Save Clean Data
# -----------------------------
df.to_csv("data/cleaned_expenses.csv", index=False)

print("\n✅ Data Cleaning Completed!")
print("\n🔹 Cleaned Data Preview:")
print(df.head())