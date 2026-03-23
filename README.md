[my_business .py](https://github.com/user-attachments/files/26197275/my_business.py)
import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd

# عنوان الموقع
st.set_page_config(page_title="حسابات مخابز البركة والنهضة والخور", layout="centered")
st.title("🥖 نظام إدارة حسابات المخابز")

# ربط الموقع بجوجل شيت (اللي حطينا لينكه في الـ Secrets)
conn = st.connection("gsheets", type=GSheetsConnection)

# قائمة المخابز
bakery_name = st.selectbox("اختر اسم المخبز:", ["البركة", "النهضة", "الخور"])

# خانات إدخال البيانات
date = st.date_input("تاريخ اليوم")
ward = st.number_input("الوارد", min_value=0)
consumption = st.number_input("الاستهلاك", min_value=0)
remaining = ward - consumption
st.info(f"المتبقي التلقائي هو: {remaining}")

if st.button("حفظ وإرسال للجدول"):
    # تجهيز البيانات عشان تروح للشيت
    new_data = pd.DataFrame([{
        "التاريخ": str(date),
        "الوارد": ward,
        "الاستهلاك": consumption,
        "المتبقي": remaining
    }])
    
    # إرسال البيانات للصفحة (Tab) اللي باسم المخبز في الشيت
    conn.create(worksheet=bakery_name, data=new_data)
    st.success(f"تم تسجيل بيانات {bakery_name} بنجاح!")
    st.balloons()
