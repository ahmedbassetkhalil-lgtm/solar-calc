import streamlit as st

# إعداد الصفحة لتكون احترافية
st.set_page_config(page_title="VYNX Portal", layout="centered")

st.title("VYNX | نظام إدارة الطاقة ⚡")
st.subheader("مرحباً بك في عالم VYNX - Welcome to VYNX")

# اختيار اللغة
lang = st.selectbox("اختر اللغة / Select Language", ["العربية", "English"])

if lang == "العربية":
    st.write("من فضلك اختر نوع المستخدم:")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("أنا عميل"):
            st.session_state.page = "customer_calc"
    with col2:
        if st.button("أنا شركة/مورد"):
            st.session_state.page = "erp_dashboard"
else:
    st.write("Please select your user type:")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("I am a Customer"):
            st.session_state.page = "customer_calc"
    with col2:
        if st.button("I am a Company/Supplier"):
            st.session_state.page = "erp_dashboard"

# منطق التنقل
if 'page' in st.session_state:
    if st.session_state.page == "customer_calc":
        st.write("---")
        st.title("حاسبة VYNX للعملاء")
        # هنا سنضع حاسبة الطاقة لاحقاً
    elif st.session_state.page == "erp_dashboard":
        st.write("---")
        st.title("VYNX ERP Dashboard")
        # هنا سنبني الـ ERP لاحقاً
