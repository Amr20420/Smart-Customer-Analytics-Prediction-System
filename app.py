import streamlit as st

st.set_page_config(
    page_title="Smart Customer Analytics",
    page_icon="🛍️",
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

st.title("🛍️ Smart Customer Analytics & Prediction System")

st.caption("AI-powered Customer Behavior Analysis")

st.markdown("---")

st.header("📌 About The Project")

st.write("""
This project is an end-to-end Machine Learning application for analyzing customer behavior
using the Online Retail II dataset.

The system helps businesses:

- 📊 Analyze customer purchasing behavior.
- 🤖 Predict whether a customer is High Value or Low Value.
- 👥 Segment customers using KMeans Clustering.
- 📈 Visualize business insights through an interactive dashboard.
""")

st.markdown("---")

st.header("🎯 Machine Learning Models")

col1, col2 = st.columns(2)

with col1:
    st.success("✔ Logistic Regression")
    st.success("✔ Decision Tree")
    st.success("✔ Random Forest")
    st.success("✔ K-Nearest Neighbors")

with col2:
    st.success("✔ KMeans Clustering")
    st.success("✔ Feature Engineering")
    st.success("✔ Customer Analytics")
    st.success("✔ Streamlit Dashboard")

st.markdown("---")



st.markdown("---")

st.info("👈 Use the sidebar to navigate between the application pages.")

st.markdown("---")
st.markdown("---")

st.markdown(
"""
### 👨‍💻 Developer

**Amr Mahmoud**

Machine Learning Engineer

Python | Data Analysis | Machine Learning | Streamlit
"""
)
