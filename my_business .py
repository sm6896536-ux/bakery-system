import streamlit as st

# عنوان الموقع
st.set_page_config(page_title="حسابات مخابز البركة والنهضة والخور", layout="centered")
st.title("🥖 نظام إدارة حسابات المخابز")

# قائمة المخابز
bakery_name = st.selectbox("اختر اسم المخبز:", ["مخبز البركة", "مخبز النهضة", "مخبز الخور"])

# خانات إدخال البيانات
date = st.date_input("تاريخ اليوم")
ward = st.number_input("الوارد (الكمية المستلمة)", min_value=0)
consumption = st.number_input("الاستهلاك (الكمية المباعة)", min_value=0)

# حساب المتبقي تلقائياً
remaining = ward - consumption
st.info(f"المتبقي التلقائي هو: {remaining}")

# خانات إضافية للعجز والزيادة
deficit = st.number_input("العجز (إن وجد)", min_value=0)
surplus = st.number_input("الزيادة (إن وجد)", min_value=0)

if st.button("حفظ وإرسال للجدول"):
    st.success(f"تم تسجيل بيانات {bakery_name} ليوم {date} بنجاح!")
    st.balloons() # حركة احتفالية بسيطة