import streamlit as st
import pandas as pd
from orchestrator.agent_orchestrator import run_agents

st.set_page_config(
    page_title="AI Autonomous Product Manager",
    layout="wide"
)

st.title("AI Autonomous Product Manager")

uploaded = st.file_uploader("Upload Feedback CSV", type=["csv"])

if uploaded:

    df = pd.read_csv(uploaded)

    reviews = df["review"].tolist()

    if st.button("Analyze Product Feedback"):

        result = run_agents(reviews)

        st.subheader("Feedback Analysis")
        st.write(result["feedback"])

        st.subheader("Suggested Features")
        st.write(result["features"])

        st.subheader("Impact Estimation")
        st.write(result["impact"])

        st.subheader("Product Roadmap")
        st.write(result["roadmap"])