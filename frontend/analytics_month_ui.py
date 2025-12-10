import streamlit as st
from datetime import datetime
import requests
import pandas as pd

API_URL = "http://localhost:8000"

def analytics_months_tab():
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Start Date", datetime(2024, 8, 1), key="month_start_date")

    with col2:
        end_date = st.date_input("End Date", datetime(2024, 12, 31), key="month_end_date")

    if st.button("Get Monthly Analytics"):
        payload = {
            "start_date": start_date.strftime("%Y-%m-%d"),
            "end_date": end_date.strftime("%Y-%m-%d")
        }

        response = requests.get(f"{API_URL}/monthly_summary/")

        #st.write("RAW RESPONSE:", response.text)  # Debug line

        response = response.json()

        data = {
            "Month": [item["month_name"] for item in response],
            "Total": [item["total"] for item in response]
        }

        df = pd.DataFrame(data)
        df_sorted = df.sort_values(by="Total", ascending=True)

        st.title("Expense Breakdown By Months")

        st.bar_chart(df_sorted.set_index("Month")["Total"], use_container_width=True)

        df_sorted["Total"] = df_sorted["Total"].map("{:.2f}".format)
        st.table(df_sorted)
