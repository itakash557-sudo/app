import streamlit as st

st.title("🧠 Mental Health Risk Analyzer")

if "usage" not in st.session_state or not st.session_state.usage:
    st.warning("⚠️ No usage data. Please track apps first.")

    if st.button("🔙 Go to Dashboard"):
        st.switch_page("pages/1_Dashboard.py")

else:
    total_time = sum(st.session_state.usage.values()) / 60

    st.write(f"⏱ Total Screen Time: {round(total_time,2)} minutes")

    # Risk Logic
    if total_time < 60:
        st.success("😊 Low Risk - Healthy usage")
    elif total_time < 180:
        st.warning("⚠️ Moderate Risk - Reduce usage")
    else:
        st.error("🚨 High Risk - Take breaks immediately!")

    # Suggestions
    st.subheader("💡 Suggestions")
    st.write("- Take a 5 min break every 30 mins")
    st.write("- Avoid continuous scrolling")
    st.write("- Do physical activity 🏃")
    st.write("- Sleep well 😴")

    if st.button("🔙 Back to Dashboard"):
        st.switch_page("pages/Dashboard.py")