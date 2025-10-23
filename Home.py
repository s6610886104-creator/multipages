import streamlit as st

st.set_page_config(page_title="Netflix Data Analysis", page_icon="🎬", layout="wide")

st.title("🎬 Netflix Movies and TV Shows Dashboard")
st.markdown("""
ยินดีต้อนรับสู่เว็บวิเคราะห์ข้อมูล **Netflix**  
ข้อมูลนี้มาจาก Kaggle (Netflix Movies and TV Shows Dataset)  
คุณสามารถดูการวิเคราะห์ได้จากเมนูด้านซ้าย 👈  

**เนื้อหาที่มีในเว็บไซต์**
1. เปรียบเทียบจำนวนภาพยนตร์กับซีรีส์  
2. แสดงประเทศที่ผลิตเนื้อหามากที่สุด  
3. วิเคราะห์จำนวนเนื้อหาแยกตามเรตติ้ง  
""")

st.image("assets/cinema.jpg", use_container_width=True)