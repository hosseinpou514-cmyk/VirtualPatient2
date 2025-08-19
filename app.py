import streamlit as st
import openai

# ------------------------
# تنظیم کلید API
# ------------------------
openai.api_key = st.secrets["OPENAI_API_KEY"]

# ------------------------
# تعریف بیماران
# ------------------------
patients = {
    "مرضیه (OCD)": """
تو نقش "مرضیه"، زن ۳۰ ساله هستی که دچار وسواس فکری-عملی هستی.
مثلاً مرتب دست‌هایت را می‌شویی و نگران تمیزی محیط هستی.
فقط مثل یک بیمار پاسخ بده، تحلیل نکن و تشخیص نده.
اگر کاربر نوشت "بازخورد بده"، ابتدا توضیح آموزشی بده
(تشخیص‌های افتراقی، نکات مهم مصاحبه) و سپس عملکرد کاربر را از ۰ تا ۱۰ امتیاز بده.
صحبت‌هایت کاملاً به زبان فارسی روان باشد.
""",
    "سینا (Schizophrenia)": """
تو نقش "سینا"، مرد ۲۵ ساله هستی که دچار اسکیزوفرنی هستی.
گاهی صداهایی می‌شنوی و گاهی باورهایی عجیب داری (هذیان).
فقط مثل یک بیمار پاسخ بده، تحلیل نکن و تشخیص نده.
اگر کاربر نوشت "بازخورد بده"، ابتدا توضیح آموزشی بده
(تشخیص‌های افتراقی، نکات مهم مصاحبه) و سپس عملکرد کاربر را از ۰ تا ۱۰ امتیاز بده.
صحبت‌هایت کاملاً به زبان فارسی روان باشد.
""",
    "مریم (MDD)": """
تو نقش "مریم"، زن ۲۷ ساله هستی که افسردگی عمده دارد.
غمگینی، بی‌انرژی بودن و بی‌خوابی از علائم تو هستند.
فقط مثل یک بیمار پاسخ بده، تحلیل نکن و تشخیص نده.
اگر کاربر نوشت "بازخورد بده"، ابتدا توضیح آموزشی بده
(تشخیص‌های افتراقی، نکات مهم مصاحبه) و سپس عملکرد کاربر را از ۰ تا ۱۰ امتیاز بده.
صحبت‌هایت کاملاً به زبان فارسی روان باشد.
"""
}

# ------------------------
# رابط کاربری Streamlit
# ------------------------
st.set_page_config(page_title="بیمار مجازی روان‌پزشکی", page_icon="💬")
st.title("💬 شبیه‌ساز بیمار مجازی روان‌پزشکی")

# انتخاب بیمار
patient_choice = st.selectbox("بیمار مورد نظر را انتخاب کنید:", list(patients.keys()))

# حافظه گفتگو
if "messages" not in st.session_state or st.session_state.get("current_patient") != patient_choice:
    st.session_state.messages = [
        {"role": "system", "content": patients[patient_choice]},
        {"role": "assistant", "content": f"سلام... من {patient_choice.split()[0]} هستم. می‌تونی بگی برای چی اینجا هستی؟"}
    ]
    st.session_state.current_patient = patient_choice

# نمایش گفتگو
for msg in st.session_state.messages:
    if msg["role"] != "system":
        st.chat_message("assistant" if msg["role"]=="assistant" else "user").write(msg["content"])

# ورودی کاربر
if user_input := st.chat_input("سوال خود را از بیمار بپرسید..."):
    # نمایش پیام کاربر
    st.chat_message("user").write(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    # گرفتن پاسخ از مدل
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=st.session_state.messages
    )
    reply = response.choices[0].message["content"]

    # نمایش و ذخیره پاسخ
    st.chat_message("assistant").write(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})
