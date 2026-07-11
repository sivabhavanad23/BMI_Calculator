import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="BMI Calculator",
    page_icon="⚖️",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.main-title{
    text-align:center;
    color:#2E86C1;
    font-size:45px;
    font-weight:bold;
}
.author{
    text-align:center;
    color:gray;
    font-size:18px;
}
.result{
    text-align:center;
    font-size:28px;
    font-weight:bold;
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<p class="main-title">⚖️ BMI Calculator</p>', unsafe_allow_html=True)
st.markdown('<p class="author">Developed by <b>Siva Bhavana Dachepalli</b></p>', unsafe_allow_html=True)

st.write("---")

# Sidebar
st.sidebar.title("About")
st.sidebar.info(
    """
    **BMI Calculator**

    Enter your height and weight to know your Body Mass Index.

    👩‍💻 Developer:
    **Siva Bhavana Dachepalli**
    """
)

# Inputs
col1, col2 = st.columns(2)

with col1:
    height_cm = st.number_input(
        "📏 Height (cm)",
        min_value=50.0,
        max_value=250.0,
        value=170.0
    )

with col2:
    weight = st.number_input(
        "⚖️ Weight (kg)",
        min_value=10.0,
        max_value=300.0,
        value=70.0
    )

st.write("")

# Button
if st.button("✅ Calculate BMI", use_container_width=True):

    height_m = height_cm / 100
    bmi = weight / (height_m ** 2)

    st.progress(min(int(bmi), 100))

    st.markdown(
        f'<p class="result">Your BMI: <span style="color:#2E86C1;">{bmi:.2f}</span></p>',
        unsafe_allow_html=True
    )

    if bmi < 18.5:
        st.warning("🟡 Underweight")
        st.info("💡 Eat a balanced diet and consult a nutritionist if needed.")

    elif bmi < 25:
        st.success("🟢 Normal Weight")
        st.balloons()
        st.info("🎉 Great! Keep maintaining a healthy lifestyle.")

    elif bmi < 30:
        st.warning("🟠 Overweight")
        st.info("🏃 Exercise regularly and eat healthy foods.")

    else:
        st.error("🔴 Obese")
        st.info("🩺 Consider consulting a healthcare professional.")

st.write("---")
st.caption("© 2026 | BMI Calculator | Developed by Siva Bhavana Dachepalli")