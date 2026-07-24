import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide"
)
# ==========================
# Sidebar
# ==========================

st.sidebar.title("🛍️ Smart Customer Analytics")

st.sidebar.markdown("---")

st.sidebar.success("Navigation")

st.sidebar.info("""
Use the pages below to navigate through the application.
""")

st.sidebar.markdown("---")

st.sidebar.write("### Project Modules")

st.sidebar.write("🏠 Home")

st.sidebar.write("📊 Dashboard")

st.sidebar.write("🤖 Customer Prediction")

st.sidebar.write("👥 Customer Segmentation")

st.sidebar.markdown("---")

st.sidebar.caption("Developed by Amr Mahmoud")
# ==========================
# Read Data
# ==========================

df = pd.read_csv("data/online_retail_clean.csv")
segments = pd.read_csv("data/customer_segments.csv")
comparison = pd.read_csv("data/models_comparison.csv")

# ==========================
# Feature Engineering
# ==========================

df["TotalAmount"] = df["Quantity"] * df["Price"]

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

df["Month"] = df["InvoiceDate"].dt.month_name()

# ==========================
# Dashboard Title
# ==========================

st.title("📊 Business Dashboard")

st.markdown("---")

# ==========================
# KPI Cards
# ==========================

total_customers = df["Customer ID"].nunique()
total_orders = df["Invoice"].nunique()
total_sales = df["TotalAmount"].sum()
countries = df["Country"].nunique()

col1, col2, col3, col4 = st.columns(4)

col1.metric("👥 Customers", f"{total_customers:,}")

col2.metric("🧾 Orders", f"{total_orders:,}")

col3.metric("💰 Revenue", f"${total_sales:,.2f}")

col4.metric("🌍 Countries", countries)

st.markdown("---")
st.markdown("---")

st.subheader("📌 Business Summary")

col1, col2 = st.columns(2)

with col1:
    st.info(f"👥 Total Customers : {total_customers:,}")

    st.info(f"🧾 Total Orders : {total_orders:,}")

with col2:
    st.success(f"💰 Revenue : ${total_sales:,.2f}")

    st.success(f"🌍 Countries : {countries}")
    
    
st.markdown("---")

st.subheader("📌 Business Summary")

col1, col2 = st.columns(2)

with col1:
    st.info(f"👥 Total Customers : {total_customers:,}")

    st.info(f"🧾 Total Orders : {total_orders:,}")

with col2:
    st.success(f"💰 Revenue : ${total_sales:,.2f}")

    st.success(f"🌍 Countries : {countries}")
# ==========================
# Top 10 Countries
# ==========================

st.subheader("🌍 Top 10 Countries")

top_country = (
    df.groupby("Country")["TotalAmount"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

fig, ax = plt.subplots(figsize=(10,5))

ax.bar(top_country.index, top_country.values)

plt.xticks(rotation=45)

st.pyplot(fig)

# ==========================
# Monthly Sales
# ==========================

st.subheader("📈 Monthly Sales")

monthly_sales = (
    df.groupby("Month")["TotalAmount"]
      .sum()
)

fig, ax = plt.subplots(figsize=(10,5))

ax.plot(monthly_sales.index, monthly_sales.values, marker="o")

plt.xticks(rotation=45)

st.pyplot(fig)

# ==========================
# Customer Segments
# ==========================

st.subheader("👥 Customer Segments")

segment_counts = segments["CustomerSegment"].value_counts()

fig, ax = plt.subplots(figsize=(8,5))

ax.bar(segment_counts.index, segment_counts.values)

plt.xticks(rotation=20)

st.pyplot(fig)
st.markdown("---")

st.subheader("📈 Business Insights")

st.write("""
✅ Most customers are located in the United Kingdom.

✅ High-value customers contribute significantly to revenue.

✅ Customer segmentation helps target marketing campaigns.

✅ Random Forest achieved the best classification performance.
""")




# ==========================
# Models Comparison
# ==========================

st.subheader("🤖 Models Comparison")

st.dataframe(comparison)

best_model = comparison.iloc[0]["Model"]

st.success(f"🏆 Best Model : {best_model}")
st.markdown("---")

st.caption("© 2026 Smart Customer Analytics & Prediction System | Developed by Amr Mahmoud")