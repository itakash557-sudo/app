import streamlit as st
import time
import webbrowser

st.title("📊 Social Media Dashboard")

# Initialize session
if "start_time" not in st.session_state:
    st.session_state.start_time = None

if "current_app" not in st.session_state:
    st.session_state.current_app = None

if "usage" not in st.session_state:
    st.session_state.usage = {}

# Start app (AUTO STOP previous 🔥)
def start_app(app, url):

    # Stop previous app
    if st.session_state.start_time and st.session_state.current_app:
        elapsed = time.time() - st.session_state.start_time
        prev = st.session_state.current_app

        st.session_state.usage[prev] = st.session_state.usage.get(prev, 0) + elapsed

    # Start new app
    st.session_state.start_time = time.time()
    st.session_state.current_app = app

    webbrowser.open(url)

# Stop manually
def stop_app():
    if st.session_state.start_time and st.session_state.current_app:
        elapsed = time.time() - st.session_state.start_time
        app = st.session_state.current_app

        st.session_state.usage[app] = st.session_state.usage.get(app, 0) + elapsed

        st.session_state.start_time = None
        st.session_state.current_app = None

# UI
st.subheader("🌐 Choose App")

col1, col2, col3 = st.columns(3)

with col1:
    st.button("▶️ YouTube", on_click=start_app, args=("YouTube", "https://youtube.com"))

with col2:
    st.button("▶️ Instagram", on_click=start_app, args=("Instagram", "https://instagram.com"))

with col3:
    st.button("▶️ WhatsApp", on_click=start_app, args=("WhatsApp", "https://web.whatsapp.com"))

st.button("⏹ Stop", on_click=stop_app)

# Live timer
if st.session_state.start_time:
    elapsed = time.time() - st.session_state.start_time
    st.success(f"⏱ Using {st.session_state.current_app}: {int(elapsed)} sec")

# Summary
if st.session_state.usage:
    st.subheader("📊 Usage Summary")
    for app, t in st.session_state.usage.items():
        st.write(f"{app}: {round(t/60,2)} min")

# Navigation
col4, col5 = st.columns(2)

with col4:
    if st.button("📊 View Results"):
        st.switch_page("pages/Result.py")

with col5:
    if st.button("🧠 Risk Analyzer"):
        st.switch_page("pages/Risk_Analyzer.py")