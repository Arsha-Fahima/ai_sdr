import streamlit as st
from modules.agent import run_sdr_agent

st.title("🤖 Autonomous AI SDR Agent")

your_company = st.text_input("Your company name")
product = st.text_area("Your product / value proposition")
icp = st.text_area("Ideal customer profile")

companies = st.slider("Target companies", 3, 20, 5)
leads = st.slider("Leads per company", 1, 10, 3)

send_now = st.checkbox("Send emails automatically")

if st.button("Run AI SDR Agent"):
    with st.spinner("Agent is researching, prospecting, and drafting emails..."):
        result = run_sdr_agent(
            your_company,
            product,
            icp,
            companies_count=companies,
            leads_per_company=leads,
            send=send_now
        )

    if result is not None:
        st.success(f"Generated {len(result)} leads")
        st.dataframe(result[["Company", "Email", "Role"]])
    else:
        st.error("No leads found")
