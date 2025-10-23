import streamlit as st
import pandas as pd
import plotly.express as px

st.title("🌍 10 ประเทศที่ผลิตเนื้อหามากที่สุดใน Netflix")

df = pd.read_csv("netflix_titles.csv")

# แยกประเทศ (บางแถวมีหลายประเทศ)
df['country'] = df['country'].fillna('Unknown')
country_list = df['country'].str.split(',').explode().str.strip()
top_countries = country_list.value_counts().head(10).reset_index()
top_countries.columns = ['Country', 'Count']

fig = px.bar(top_countries, x='Country', y='Count', 
             color='Country', title='Top 10 ประเทศที่ผลิตเนื้อหามากที่สุดใน Netflix')
st.plotly_chart(fig, use_container_width=True)
