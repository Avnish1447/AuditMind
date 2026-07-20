import streamlit as st

st.set_page_config(page_title="AIH RM Recommendations", layout="wide")

st.title("Multi-Agent Recommendation System")
st.caption("Streamlit fallback demo for RM recommendation review.")

customer_id = st.text_input("Customer ID", value="CUST-1001")
annual_income = st.number_input("Annual income", min_value=0, value=800000, step=50000)
travel_spend = st.number_input("Monthly travel spend", min_value=0, value=45000, step=5000)
has_credit_card = st.checkbox("Has credit card", value=False)

score = 0.78 if travel_spend > 25000 and not has_credit_card else 0.42

st.subheader("Recommendation")
st.metric("Credit card uptake probability", f"{score:.0%}")
st.write(
    f"Customer {customer_id} earns INR {annual_income:,}/year. "
    "Pitch a rewards-led credit card if travel spend remains high."
)

