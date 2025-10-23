import streamlit as st
import pandas as pd
import plotly.express as px

st.title("⭐ วิเคราะห์เรตติ้งของเนื้อหาใน Netflix")

df = pd.read_csv("netflix_titles.csv")

rating_count = df['rating'].value_counts().head(10).reset_index()
rating_count.columns = ['Rating', 'Count']

fig = px.bar(rating_count, x='Rating', y='Count', 
             color='Rating', title='จำนวนเนื้อหาตามเรตติ้ง (Top 10)')
st.plotly_chart(fig, use_container_width=True)
