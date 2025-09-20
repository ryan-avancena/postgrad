import streamlit as st
import pandas as pd

df = pd.read_csv("./datasets/fake_job_postings.csv")

role = st.selectbox("Choose a role:", df["title"].unique())
st.write(df[df["title"] == role])