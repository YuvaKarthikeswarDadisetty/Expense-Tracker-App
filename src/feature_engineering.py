import pandas as pd

# Load cleaned data
df = pd.read_csv("data/cleaned_expenses.csv")

# Convert Date again (safety)
df["Date"] = pd.to_datetime(df["Date"])

# -----------------------------
# 1. Month Name
# -----------------------------
df["Month_Name"] = df["Date"].dt.month_name()

# -----------------------------
# 2. Day of Week
# -----------------------------
df["Day_of_Week"] = df["Date"].dt.day_name()

# -----------------------------
# 3. Weekend Indicator
# -----------------------------
df["Is_Weekend"] = df["Day_of_Week"].isin(["Saturday", "Sunday"])

# -----------------------------
# 4. Expense Level Classification
# -----------------------------
def classify_expense(amount):
    if amount < 500:
        return "Low"
    elif amount < 3000:
        return "Medium"
    else:
        return "High"

df["Expense_Level"] = df["Amount"].apply(classify_expense)

# -----------------------------
# 5. Cumulative Spending
# -----------------------------
df = df.sort_values("Date")
df["Cumulative_Spend"] = df["Amount"].cumsum()

# -----------------------------
# 6. Daily Total Spending
# -----------------------------
daily_total = df.groupby("Date")["Amount"].sum().reset_index()
daily_total.rename(columns={"Amount": "Daily_Total"}, inplace=True)

df = pd.merge(df, daily_total, on="Date", how="left")

# -----------------------------
# Save Enhanced Dataset
# -----------------------------
df.to_csv("data/enhanced_expenses.csv", index=False)

print("✅ Feature Engineering Completed!")
print("\n🔹 Enhanced Data Preview:")
print(df.head())