
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Sahulat Dashboard",
    page_icon="🏠",
    layout="wide"
)

st.title("🏠 SAHULAT")
st.subheader("Everyday Services Analytics Dashboard")

# Load datasets
try:
    bookings = pd.read_csv("Cleaned_data/bookings_cleaned.csv")
    customers = pd.read_csv("Cleaned_data/customers_cleaned.csv")
    payments = pd.read_csv("Cleaned_data/payments_cleaned.csv")

except FileNotFoundError as e:
    st.error(f"CSV file missing: {e}")
    st.stop()

# KPI Cards
c1, c2, c3 = st.columns(3)

c1.metric("Total Bookings", len(bookings))
c2.metric("Total Customers", len(customers))
c3.metric("Total Payments", len(payments))

st.divider()

# Booking Status Chart
st.subheader("📊 Booking Status")

status_data = bookings["status"].value_counts().reset_index()
status_data.columns = ["Status", "Count"]

fig1 = px.bar(
    status_data,
    x="Status",
    y="Count",
    title="Booking Status Analysis"
)

st.plotly_chart(fig1, use_container_width=True)

# Customer Area Chart
st.subheader("📍 Customer Areas")

area_data = customers["area"].value_counts().reset_index()
area_data.columns = ["Area", "Customers"]

fig2 = px.bar(
    area_data.head(10),
    x="Area",
    y="Customers",
    title="Top Customer Areas"
)

st.plotly_chart(fig2, use_container_width=True)

# Payment Methods Chart
st.subheader("💳 Payment Methods")

fig3 = px.pie(
    payments,
    names="method",
    title="Payment Methods Distribution"
)

st.plotly_chart(fig3, use_container_width=True)


st.divider()
st.subheader("Explore Cleaned Data")

tab1, tab2, tab3 = st.tabs([
    "Bookings", "Customers", "Payments"
])

with tab1:
    st.dataframe(bookings, use_container_width=True)

with tab2:
    st.dataframe(customers, use_container_width=True)

with tab3:
    st.dataframe(payments, use_container_width=True)

st.success("Sahulat Dashboard Successfully Loaded!")

st.caption("FemHack 2026 | AI & Data Science | Batch 16")
