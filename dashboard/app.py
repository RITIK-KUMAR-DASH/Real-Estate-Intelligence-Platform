import streamlit as st
import pandas as pd

df = pd.read_csv("data/real_estate.csv")

st.title("Real Estate Dashboard")

st.bar_chart(df.groupby("city")["price"].mean())