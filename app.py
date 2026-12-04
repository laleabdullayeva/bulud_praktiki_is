
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Cloud Analytics", layout="wide")

st.title("Cloud Analytics Dashboard")
st.write("Bulud platformasında məlumatların analizi")

data = pd.DataFrame({
    "Ay": ["Yanvar", "Fevral", "Mart", "Aprel", "May"],
    "İstifadəçilər": [120, 180, 150, 250, 320],
    "Yaddaş (GB)": [20, 35, 30, 50, 65]
})

st.subheader("Ümumi statistika")

col1, col2 = st.columns(2)
col1.metric("İstifadəçilər", "320")
col2.metric("Yaddaş istifadəsi", "65 GB")

st.subheader("İstifadəçi statistikası")
st.bar_chart(data.set_index("Ay")["İstifadəçilər"])

st.subheader("Məlumat cədvəli")
st.dataframe(data, use_container_width=True)
