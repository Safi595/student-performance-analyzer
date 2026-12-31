from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Student Performance Analyzer")
st.title("Student Performance Analyzer")

uploaded = st.file_uploader("Student marks CSV upload karein (optional)", type=["csv"])
df = None

if uploaded is not None:
    df = pd.read_csv(uploaded)
else:
    csv_files = sorted(Path("data").glob("*.csv")) if Path("data").exists() else []
    if csv_files:
        selected_csv = st.selectbox("Repo dataset chunein:", [str(f) for f in csv_files])
        df = pd.read_csv(selected_csv)

if df is not None and not df.empty:
    st.subheader("Data Preview")
    st.dataframe(df, use_container_width=True)

    num_cols = df.select_dtypes(include="number").columns.tolist()
    if num_cols:
        st.subheader("Subject / Score Summary")
        summary = pd.DataFrame({
            "Average": df[num_cols].mean().round(2),
            "Highest": df[num_cols].max(),
            "Lowest": df[num_cols].min(),
        })
        st.dataframe(summary, use_container_width=True)
        st.bar_chart(df[num_cols].mean())
    else:
        st.info("Is CSV mein numeric score columns nahi mile.")
else:
    st.info("Analysis dekhne ke liye upar CSV file upload karein.")
