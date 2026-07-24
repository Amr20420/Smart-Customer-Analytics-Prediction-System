import streamlit as st
import pandas as pd
import joblib

# ==========================
# Page Config
# ==========================

st.set_page_config(
    page_title="Customer Prediction",
    page_icon="🤖",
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
st.title("🤖 Customer Value Prediction")

st.markdown("---")

# ==========================
# Load Model
# ==========================

model = joblib.load("models/best_model.pkl")
scaler = joblib.load("models/scaler.pkl")

# ==========================
# User Inputs
# ==========================

quantity = st.number_input("Quantity", min_value=1, value=1)

price = st.number_input("Price", min_value=0.0, value=1.0)

customer_id = st.number_input("Customer ID", min_value=0, value=17850)

year = st.selectbox("Year", [2010, 2011])

month = st.slider("Month", 1, 12, 1)

day = st.slider("Day", 1, 31, 1)

hour = st.slider("Hour", 0, 23, 12)

total_items = st.number_input("Total Items", min_value=1, value=10)

unique_products = st.number_input("Unique Products", min_value=1, value=5)

purchase_count = st.number_input("Purchase Count", min_value=1, value=1)

country = st.selectbox(
    "Country",
    [
        "United Kingdom",
        "Germany",
        "France",
        "Spain",
        "Netherlands",
        "Belgium",
        "Switzerland",
        "Portugal"
    ]
)

# ==========================
# Country Encoding
# ==========================

country_mapping = {
    "United Kingdom":0,
    "Germany":1,
    "France":2,
    "Spain":3,
    "Netherlands":4,
    "Belgium":5,
    "Switzerland":6,
    "Portugal":7
}

country = country_mapping[country]

# ==========================
# Prediction
# ==========================

if st.button("Predict"):

    data = pd.DataFrame([[
        quantity,
        price,
        customer_id,
        country,
        year,
        month,
        day,
        hour,
        total_items,
        unique_products,
        purchase_count
    ]], columns=[
        "Quantity",
        "Price",
        "Customer ID",
        "Country",
        "Year",
        "Month",
        "Day",
        "Hour",
        "TotalItems",
        "UniqueProducts",
        "CustomerPurchaseCount"
    ])

    data = scaler.transform(data)

    prediction = model.predict(data)[0]

    probability = model.predict_proba(data)[0].max()

    st.markdown("---")

    if prediction == 1:

        st.success("✅ High Value Customer")

    st.balloons()

    st.info("""
Recommendation

• Offer Premium Products

• Give Loyalty Rewards

• Send Personalized Offers
""")

else:

    st.error("❌ Low Value Customer")

    st.warning("""
Recommendation

• Send Discount Coupons

• Launch Marketing Campaigns

• Recommend Popular Products
""")
st.markdown("---")

st.caption("© 2026 Smart Customer Analytics & Prediction System | Developed by Amr Mahmoud")