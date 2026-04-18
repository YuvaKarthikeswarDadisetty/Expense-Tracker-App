import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
import os

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="AI Expense Intelligence System",
    layout="wide"
)

# -----------------------------
# CUSTOM CSS (PREMIUM DARK GOLD)
# -----------------------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f0f0f, #1c1c1c);
    color: white;
}
section[data-testid="stSidebar"] {
    background-color: #111;
    border-right: 1px solid #d4af37;
}
h1, h2, h3 {
    color: #d4af37;
}
.metric-card {
    background: #1a1a1a;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #d4af37;
    box-shadow: 0px 0px 15px rgba(212,175,55,0.2);
    text-align: center;
}
.metric-title {
    font-size: 14px;
    color: #aaa;
}
.metric-value {
    font-size: 26px;
    font-weight: bold;
    color: #d4af37;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------
# LOAD DATA
# -----------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("data/enhanced_expenses.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    return df

df = load_data()

# -----------------------------
# LOAD ML MODEL (SAFE LOAD)
# -----------------------------
model = None
if os.path.exists("models/expense_model.pkl"):
    model = joblib.load("models/expense_model.pkl")

# -----------------------------
# SIDEBAR FILTERS
# -----------------------------
st.sidebar.title("🔎 Filters")

category_filter = st.sidebar.multiselect(
    "Category",
    df["Category"].unique(),
    default=df["Category"].unique()
)

month_filter = st.sidebar.multiselect(
    "Month",
    sorted(df["Month"].unique()),
    default=sorted(df["Month"].unique())
)

filtered_df = df[
    (df["Category"].isin(category_filter)) &
    (df["Month"].isin(month_filter))
]

# -----------------------------
# HEADER
# -----------------------------
st.markdown("<h1>💰 AI Expense Intelligence Dashboard</h1>", unsafe_allow_html=True)
st.markdown("<hr style='border:1px solid #d4af37;'>", unsafe_allow_html=True)

# -----------------------------
# KPI SECTION
# -----------------------------
col1, col2, col3 = st.columns(3)

col1.markdown(f"""
<div class="metric-card">
<div class="metric-title">Total Spending</div>
<div class="metric-value">₹{filtered_df['Amount'].sum():,.0f}</div>
</div>
""", unsafe_allow_html=True)

col2.markdown(f"""
<div class="metric-card">
<div class="metric-title">Average Spending</div>
<div class="metric-value">₹{filtered_df['Amount'].mean():,.0f}</div>
</div>
""", unsafe_allow_html=True)

col3.markdown(f"""
<div class="metric-card">
<div class="metric-title">Transactions</div>
<div class="metric-value">{len(filtered_df)}</div>
</div>
""", unsafe_allow_html=True)

# -----------------------------
# GOLD COLOR PALETTE
# -----------------------------
gold_colors = ["#d4af37", "#c9a227", "#b8962e", "#e6c76e", "#a67c00"]

# -----------------------------
# CATEGORY CHART
# -----------------------------
st.markdown("### 📊 Category-wise Spending")

category_data = filtered_df.groupby("Category")["Amount"].sum().sort_values()

fig1, ax1 = plt.subplots()

sns.barplot(
    x=category_data.values,
    y=category_data.index,
    hue=category_data.index,
    palette=gold_colors,
    legend=False,
    ax=ax1
)

ax1.set_facecolor("#1c1c1c")
fig1.patch.set_facecolor("#1c1c1c")
ax1.tick_params(colors='white')

st.pyplot(fig1)

# -----------------------------
# MONTHLY TREND
# -----------------------------
st.markdown("### 📈 Monthly Trend")

monthly_data = filtered_df.groupby("Month")["Amount"].sum()

fig2, ax2 = plt.subplots()

sns.lineplot(
    x=monthly_data.index,
    y=monthly_data.values,
    marker="o",
    color="#d4af37",
    ax=ax2
)

ax2.set_facecolor("#1c1c1c")
fig2.patch.set_facecolor("#1c1c1c")
ax2.tick_params(colors='white')

st.pyplot(fig2)

# -----------------------------
# DISTRIBUTION
# -----------------------------
st.markdown("### 📉 Expense Distribution")

fig3, ax3 = plt.subplots()

sns.histplot(
    filtered_df["Amount"],
    bins=30,
    kde=True,
    color="#d4af37",
    ax=ax3
)

ax3.set_facecolor("#1c1c1c")
fig3.patch.set_facecolor("#1c1c1c")
ax3.tick_params(colors='white')

st.pyplot(fig3)

# -----------------------------
# WEEKEND VS WEEKDAY
# -----------------------------
st.markdown("### 🧍 Weekend vs Weekday")

week_data = filtered_df.groupby("Is_Weekend")["Amount"].sum()

fig4, ax4 = plt.subplots()

ax4.pie(
    week_data,
    labels=["Weekday", "Weekend"],
    autopct="%1.1f%%",
    colors=["#888888", "#d4af37"]
)

fig4.patch.set_facecolor("#1c1c1c")

st.pyplot(fig4)

# -----------------------------
# AI PREDICTION
# -----------------------------
st.markdown("### 🔮 AI Expense Prediction")

if model:
    day = st.slider("Select Day", 1, 31, 15)
    month = st.slider("Select Month", 1, 12, 6)

    prediction = model.predict([[day, month]])

    st.success(f"Predicted Expense: ₹{prediction[0]:,.2f}")
else:
    st.warning("⚠️ Train ML model to enable predictions")

# -----------------------------
# AI INSIGHTS
# -----------------------------
st.markdown("### 🧠 AI Insights")

avg_spend = filtered_df["Amount"].mean()

if avg_spend > 3000:
    st.warning("⚠️ High average spending detected!")

if filtered_df["Amount"].max() > 10000:
    st.error("🚨 Unusual high transaction detected!")

if filtered_df["Is_Weekend"].mean() > 0.4:
    st.info("📊 Significant weekend spending pattern observed")

# -----------------------------
# DATA TABLE
# -----------------------------
st.markdown("### 📄 Data Preview")
st.dataframe(filtered_df, use_container_width=True)

# -----------------------------
# FOOTER
# -----------------------------
st.markdown("<hr style='border:1px solid #d4af37;'>", unsafe_allow_html=True)
st.markdown("<center>⚡ AI-Powered Expense Intelligence System</center>", unsafe_allow_html=True)