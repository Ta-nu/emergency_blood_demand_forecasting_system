from pathlib import Path
import streamlit as st
import pandas as pd

# Find the main project folder
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Path of the final risk report created in the notebook
REPORT_PATH = PROJECT_ROOT / "outputs" / "blood_group_shortage_risk_report.csv"

st.set_page_config(
    page_title="Emergency Blood Demand Forecasting System",
    layout="wide"
)

st.title("Emergency Blood Demand Forecasting System")

st.write(
    "This dashboard shows estimated blood demand, shortage risk, "
    "and recommended actions for each blood group."
)

# Read the final CSV file
report = pd.read_csv(REPORT_PATH)

st.subheader("Blood Group Shortage Risk Report")
st.dataframe(report, use_container_width=True)

st.subheader("Estimated 7-Day Blood Demand by Blood Group")

st.bar_chart(
    report.set_index("blood_group")["estimated_7_day_demand"]
)

st.subheader("Priority Blood Groups")

priority_groups = report[
    report["risk_level"].isin(["Critical", "High"])
]

st.dataframe(priority_groups, use_container_width=True)

st.info(
    "Note: This project uses synthetic demand data and estimated "
    "blood-group distribution values for academic demonstration."
)