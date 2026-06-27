import streamlit as st

st.set_page_config(page_title="VYNX Portal", layout="centered")

# --- التحكم في الحالة ---
if 'page' not in st.session_state:
    st.session_state.page = "home"

# --- الواجهة الرئيسية ---
def main_page():
    st.title("VYNX | نظام إدارة الطاقة ⚡")
    st.subheader("Welcome to VYNX - مرحباً بك في عالم VYNX")
    
    lang = st.selectbox("Select Language / اختر اللغة", ["English", "العربية"])
    
    if lang == "العربية":
        st.write("من فضلك اختر نوع المستخدم:")
        col1, col2 = st.columns(2)
        if col1.button("أنا عميل"):
            st.session_state.page = "customer_calc"
            st.rerun()
        if col2.button("أنا شركة/مورد"):
            st.session_state.page = "erp_dashboard"
            st.rerun()
    else:
        st.write("Please select your user type:")
        col1, col2 = st.columns(2)
        if col1.button("I am a Customer"):
            st.session_state.page = "customer_calc"
            st.rerun()
        if col2.button("I am a Company/Supplier"):
            st.session_state.page = "erp_dashboard"
            st.rerun()

# --- حاسبة العميل ---
def customer_calc():
    st.title("حاسبة VYNX للعملاء")
    st.write("أدخل بيانات استهلاكك للحصول على عرض تقديري.")
    consumption = st.number_input("الاستهلاك الشهري (kWh)")
    if st.button("احسب العائد"):
        st.info(f"بناءً على استهلاك {consumption} كيلووات، VYNX تقترح عليك...")
    
    if st.button("العودة للرئيسية"):
        st.session_state.page = "home"
        st.rerun()

# --- لوحة الـ ERP للمورد ---
def erp_dashboard():
    st.title("VYNX ERP Dashboard")
    st.write("لوحة التحكم الخاصة بالموردين والشركات.")
    
    if st.button("العودة للرئيسية"):
        st.session_state.page = "home"
        st.rerun()

# --- التوجيه ---
if st.session_state.page == "home":
    main_page()
elif st.session_state.page == "customer_calc":
    customer_calc()
elif st.session_state.page == "erp_dashboard":
    erp_dashboard()
