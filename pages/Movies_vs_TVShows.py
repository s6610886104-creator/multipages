import streamlit as st
import pandas as pd
import plotly.express as px

st.title("🎞️ เปรียบเทียบจำนวน Movies และ TV Shows")

# โหลดข้อมูล
df = pd.read_csv("netflix_titles.csv")

# นับจำนวน
type_count = df['type'].value_counts().reset_index()
type_count.columns = ['Type', 'Count']

# สร้าง Pie chart
fig = px.pie(type_count, names='Type', values='Count',
             title='สัดส่วนระหว่างภาพยนตร์และซีรีส์ใน Netflix',
             color_discrete_sequence=px.colors.qualitative.Set2)

st.plotly_chart(fig, use_container_width=True)
