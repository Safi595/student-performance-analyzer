from pathlib import Path
import pandas as pd
from pandas.errors import EmptyDataError
import streamlit as st

st.set_page_config(page_title="Student Performance Analyzer")
st.title("Student Performance Analyzer")

SAMPLE_DATA = pd.DataFrame({
    "Student": ("Ali", "Ayesha", "Hamza", "Zainab", "Usman"),
    "Math": (85, 92, 78, 95, 88),
    "Physics": (80, 89, 74, 91, 84),
    "CS": (90, 94, 82, 96, 87),
})

uploaded = st.file_uploader("Student marks CSV upload karein (optional)", type=("csv",))
df = None

if uploaded is not None:
    try:
        df = pd.read_csv(uploaded)
    except EmptyDataError:
        st.warning("Uploaded CSV file khali hai.")
else:
    csv_files = sorted(Path("data").glob("*.csv")) if Path("data").exists() else ()
    if csv_files:
        selected_csv = st.selectbox("Repo dataset chunein:", tuple(str(f) for f in csv_files))
        try:
            df = pd.read_csv(selected_csv)
        except EmptyDataError:
            st.info(f"`{selected_csv}` khali thi, is liye sample data dikhaya ja raha hai.")
            df = SAMPLE_DATA
    else:
        df = SAMPLE_DATA

if df is not None and not df.empty:
    st.subheader("Data Preview")
    st.dataframe(df, use_container_width=True)

    num_cols = list(df.select_dtypes(include="number").columns)
    if num_cols:
        st.subheader("Subject / Score Summary")
        summary = pd.DataFrame({
            "Average": df.loc[:, num_cols].mean().round(2),
            "Highest": df.loc[:, num_cols].max(),
            "Lowest": df.loc[:, num_cols].min(),
        })
        st.dataframe(summary, use_container_width=True)
        st.bar_chart(df.loc[:, num_cols].mean())
    else:
        st.info("Is CSV mein numeric score columns nahi mile.")
