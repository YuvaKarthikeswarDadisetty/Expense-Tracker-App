import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load enhanced data
df = pd.read_csv("data/enhanced_expenses.csv")

# Style settings
sns.set(style="whitegrid")

# -----------------------------
# 1. Category Spending (Enhanced)
# -----------------------------
category_spend = df.groupby("Category")["Amount"].sum().sort_values()

plt.figure(figsize=(10, 6))
sns.barplot(x=category_spend.values, y=category_spend.index)
plt.title("💰 Category-wise Spending Analysis", fontsize=14)
plt.xlabel("Total Amount")
plt.ylabel("Category")
plt.tight_layout()
plt.savefig("outputs/advanced_category_spending.png")

# -----------------------------
# 2. Monthly Trend (Enhanced)
# -----------------------------
monthly_spend = df.groupby("Month")["Amount"].sum()

plt.figure(figsize=(10, 6))
sns.lineplot(x=monthly_spend.index, y=monthly_spend.values, marker="o")
plt.title("📈 Monthly Spending Trend", fontsize=14)
plt.xlabel("Month")
plt.ylabel("Total Spending")
plt.tight_layout()
plt.savefig("outputs/advanced_monthly_trend.png")

# -----------------------------
# 3. Weekend vs Weekday
# -----------------------------
weekend_data = df.groupby("Is_Weekend")["Amount"].sum()

plt.figure(figsize=(6, 6))
plt.pie(weekend_data, labels=["Weekday", "Weekend"], autopct="%1.1f%%")
plt.title("🧍 Weekend vs Weekday Spending")
plt.savefig("outputs/weekend_vs_weekday.png")

# -----------------------------
# 4. Expense Level Distribution
# -----------------------------
plt.figure(figsize=(8, 6))
sns.countplot(data=df, x="Expense_Level")
plt.title("📊 Expense Level Distribution")
plt.savefig("outputs/expense_level_distribution.png")

# -----------------------------
# 5. Daily Spending Distribution
# -----------------------------
plt.figure(figsize=(10, 6))
sns.histplot(df["Amount"], bins=30, kde=True)
plt.title("📉 Distribution of Expenses")
plt.savefig("outputs/spending_distribution.png")

print("✅ Advanced Visualizations Created!")