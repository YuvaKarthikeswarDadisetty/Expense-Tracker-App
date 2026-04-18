import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned data
df = pd.read_csv("data/cleaned_expenses.csv")

# -----------------------------
# Basic Info
# -----------------------------
print("🔹 Dataset Overview:")
print(df.head())

print("\n🔹 Summary Statistics:")
print(df.describe())

# -----------------------------
# Category-wise Spending
# -----------------------------
category_spend = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)

print("\n🔹 Category-wise Spending:")
print(category_spend)

# -----------------------------
# Monthly Spending
# -----------------------------
monthly_spend = df.groupby("Month")["Amount"].sum()

print("\n🔹 Monthly Spending:")
print(monthly_spend)

# -----------------------------
# Payment Method Analysis
# -----------------------------
payment_spend = df.groupby("Payment_Method")["Amount"].sum()

print("\n🔹 Payment Method Spending:")
print(payment_spend)

# -----------------------------
# Visualization
# -----------------------------

# 1. Category-wise Bar Chart
plt.figure()
sns.barplot(x=category_spend.index, y=category_spend.values)
plt.title("Category-wise Spending")
plt.xticks(rotation=45)
plt.savefig("outputs/category_spending.png")

# 2. Monthly Trend Line Chart
plt.figure()
sns.lineplot(x=monthly_spend.index, y=monthly_spend.values, marker="o")
plt.title("Monthly Spending Trend")
plt.savefig("outputs/monthly_trend.png")

# 3. Payment Method Pie Chart
plt.figure()
payment_spend.plot(kind="pie", autopct="%1.1f%%")
plt.title("Payment Method Distribution")
plt.ylabel("")
plt.savefig("outputs/payment_distribution.png")

print("\n✅ EDA Completed! Charts saved in outputs/")