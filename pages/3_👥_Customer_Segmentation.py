import streamlit as st
import pandas as pd
import joblib

# ==========================
# Page Config
# ==========================

st.set_page_config(
    page_title="Customer Segmentation",
    page_icon="👥",
    layout="centered"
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
st.title("👥 Customer Segmentation")

st.markdown("""
Enter the customer's RFM values to determine their customer segment.
""")

st.markdown("---")

# ==========================
# Load Models
# ==========================

kmeans = joblib.load("models/kmeans_model.pkl")
scaler = joblib.load("models/cluster_scaler.pkl")

# ==========================
# User Inputs
# ==========================

recency = st.number_input(
    "Recency (Days Since Last Purchase)",
    min_value=0,
    value=30
)

frequency = st.number_input(
    "Frequency (Number of Purchases)",
    min_value=1,
    value=5
)

monetary = st.number_input(
    "Monetary (Total Spending)",
    min_value=0.0,
    value=1000.0
)

# ==========================
# Prediction
# ==========================

if st.button("Segment Customer"):

    data = pd.DataFrame(
        [[recency, frequency, monetary]],
        columns=["Recency", "Frequency", "Monetary"]
    )

    data_scaled = scaler.transform(data)

    cluster = kmeans.predict(data_scaled)[0]

    segments = {
        0: "🟢 Loyal Customer",
        1: "🔴 At Risk Customer",
        2: "👑 VIP Customer",
        3: "🟡 Regular Customer"
    }

    st.markdown("---")

    st.success(f"Customer Segment: {segments[cluster]}")
st.markdown("---")

st.caption("© 2026 Smart Customer Analytics & Prediction System | Developed by Amr Mahmoud")