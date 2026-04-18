import pandas as pd

# Load enhanced dataset
df = pd.read_csv("data/enhanced_expenses.csv")

# -----------------------------
# 1. Top Spending Category
# -----------------------------
category_spend = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)
top_category = category_spend.idxmax()

# -----------------------------
# 2. Average Daily Spending
# -----------------------------
daily_spend = df.groupby("Date")["Amount"].sum()
avg_daily_spend = daily_spend.mean()

# -----------------------------
# 3. Overspending Detection
# -----------------------------
threshold = avg_daily_spend * 1.5
overspending_days = daily_spend[daily_spend > threshold]

# -----------------------------
# 4. Weekend vs Weekday Analysis
# -----------------------------
weekend_spend = df[df["Is_Weekend"] == True]["Amount"].sum()
weekday_spend = df[df["Is_Weekend"] == False]["Amount"].sum()

# -----------------------------
# 5. High Expense Transactions
# -----------------------------
high_expenses = df[df["Expense_Level"] == "High"]

# -----------------------------
# 6. Monthly Growth
# -----------------------------
monthly_spend = df.groupby("Month")["Amount"].sum()
growth = monthly_spend.pct_change()

# -----------------------------
# PRINT INSIGHTS
# -----------------------------
print("\n📊 ===== ADVANCED INSIGHTS =====")

print(f"\n🔹 Top Spending Category: {top_category}")

print(f"\n🔹 Average Daily Spend: ₹{avg_daily_spend:.2f}")

print(f"\n🔹 Overspending Days (>1.5x avg): {len(overspending_days)} days")

print(f"\n🔹 Weekend Spending: ₹{weekend_spend}")
print(f"🔹 Weekday Spending: ₹{weekday_spend}")

print(f"\n🔹 High Expense Transactions: {len(high_expenses)}")

print("\n🔹 Monthly Growth Rate:")
print(growth)

# Save outputs
overspending_days.to_csv("outputs/overspending_days.csv")
category_spend.to_csv("outputs/category_summary.csv")

print("\n✅ Advanced Analysis Completed!")