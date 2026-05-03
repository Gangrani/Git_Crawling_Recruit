import streamlit as st
import pandas as pd
import os

st.title("Title")

def read_csv_safe(path):
    try:
        return pd.read_csv(path, encoding="utf-8")
    except UnicodeDecodeError:
        return pd.read_csv(path, encoding="cp949")

if st.button("Recruit Searching"):

    df_list = []

    if os.path.exists("data_tmp/data_jobkorea.csv"):
        df_list.append(read_csv_safe("data_tmp/data_jobkorea.csv"))

    if os.path.exists("data_tmp/data_saramin.csv"):
        df_list.append(read_csv_safe("data_tmp/data_saramin.csv"))

    if df_list:
        df = pd.concat(df_list, ignore_index=True)
        df = df.loc[:, ~df.columns.duplicated()]

        view_cols = ["Site", "Col_Company", "Col_Recruit"]
        st.dataframe(df[view_cols])

        summary = df.groupby("Site").size().reset_index(name="Count")
        summary["Ratio"] = (summary["Count"] / summary["Count"].sum() * 100).round(2)

        st.dataframe(summary)

        st.subheader("Recruitment Ratio")
        st.bar_chart(summary.set_index("Site")["Ratio"])

    else:
        st.write("데이터가 없습니다.")

    