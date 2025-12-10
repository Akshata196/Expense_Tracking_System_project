import streamlit as st
from datetime import datetime
import requests
import pandas as pd


API_URL = "http://localhost:8000"


def analytics_category_tab():
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Start Date", datetime(2024, 8, 1))

    with col2:
        end_date = st.date_input("End Date", datetime(2024, 8, 5))

    if st.button("Get Analytics"):
        payload = {
            "start_date": start_date.strftime("%Y-%m-%d"),
            "end_date": end_date.strftime("%Y-%m-%d")
        }

        response = requests.post(f"{API_URL}/analytics/", json=payload)
        response = response.json()



        data = {
            "Category": list(response.keys()),
            "Total": [response[category]["total"] for category in response],
            "Percentage": [response[category]["percentage"] for category in response]
        }

        df = pd.DataFrame(data)
        df_sorted = df.sort_values(by="Percentage", ascending=False)

        st.title("Expense Breakdown By Category")

        st.bar_chart(data=df_sorted.set_index("Category")['Percentage'], use_container_width=True)

        df_sorted["Total"] = df_sorted["Total"].map("{:.2f}".format)
        df_sorted["Percentage"] = df_sorted["Percentage"].map("{:.2f}".format)

        st.table(df_sorted)
#


# API_URL = "http://localhost:8000"
# def analytics_category_tab():
#     col1, col2 = st.columns(2)
#
#     with col1:
#         start_date = st.date_input("Start Date", datetime(2024, 8, 1))
#
#     with col2:
#         end_date = st.date_input("End Date", datetime(2024, 8, 5))
#
#     if st.button("Get Analytics"):
#         payload = {
#             "start_date": start_date.strftime("%Y-%m-%d"),
#             "end_date": end_date.strftime("%Y-%m-%d")
#         }
#
#         try:
#             response = requests.post(f"{API_URL}/analytics/category", json=payload)
#             response.raise_for_status()  # throws error if API failed
#             response = response.json()
#
#         except Exception as e:
#             st.error(f"API Error: {e}")
#             return
#
#         if not response:
#             st.warning("No data found for selected date range.")
#             return
#
#         # Convert API response to table format
#         categories = list(response.keys())
#         totals = [response[c]["total"] for c in categories]
#         percentages = [response[c]["percentage"] for c in categories]
#
#         df = pd.DataFrame({
#             "Category": categories,
#             "Total": totals,
#             "Percentage": percentages
#         })
#
#         df_sorted = df.sort_values(by="Percentage", ascending=False)
#
#         st.title("📊 Expense Breakdown By Category")
#
#         # Correct bar chart usage
#         chart_data = df_sorted.set_index("Category")[["Percentage"]]
#         st.bar_chart(chart_data)
#
#         # Format numbers
#         df_sorted["Total"] = df_sorted["Total"].map("{:.2f}".format)
#         df_sorted["Percentage"] = df_sorted["Percentage"].map("{:.2f}".format)
#
#         st.table(df_sorted)
