import streamlit as st
import time
import matplotlib.pyplot as plt

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Screen Time Analyzer", page_icon="📱", layout="wide")

# ---------------- CUSTOM CSS ----------------
st.markdown("""
    <style>
    body {
        background-color: #0E1117;
        color: white;
    }
    .main {
        background-color: #0E1117;
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border-radius: 10px;
        height: 50px;
        width: 100%;
        font-size: 18px;
    }
    .card {
        background-color: #1E1E2F;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0px 0px 10px rgba(0,0,0,0.5);
    }
    </style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.title("📱 Screen Time & Mental Wellness Analyzer")
st.markdown("### Analyze your usage & improve your lifestyle")

# ---------------- SESSION STATE ----------------
if 'current_app' not in st.session_state:
    st.session_state.current_app = None

if 'start_time' not in st.session_state:
    st.session_state.start_time = time.time()

if 'usage' not in st.session_state:
    st.session_state.usage = {
        "YouTube": 0,
        "Instagram": 0,
        "Gaming": 0
    }


# ---------------- TIMER ----------------
if st.session_state.current_app:
    current_time = time.time()
    elapsed = int(current_time - st.session_state.start_time)

    st.markdown(f"### ⏱ Current App: {st.session_state.current_app}")
    st.markdown(f"### ⏱ Session Time: {elapsed} sec")

    st.session_state.usage[st.session_state.current_app] += elapsed
    st.session_state.start_time = current_time

# ---------------- CARDS ----------------
st.markdown("## 📊 Usage Overview")

col1, col2, col3 = st.columns(3)

for i, (app, seconds) in enumerate(st.session_state.usage.items()):
    mins = seconds // 60
    secs = seconds % 60

    with [col1, col2, col3][i]:
        st.markdown(f"""
        <div class="card">
            <h3>{app}</h3>
            <p>{mins} min {secs} sec</p>
        </div>
        """, unsafe_allow_html=True)

# ---------------- PIE CHART ----------------
st.markdown("## 📈 Usage Distribution")

labels = list(st.session_state.usage.keys())
values = list(st.session_state.usage.values())

if sum(values) > 0:
    fig, ax = plt.subplots()
    ax.pie(values, labels=labels, autopct='%1.1f%%')
    st.pyplot(fig)
else:
    st.info("No usage data yet")

# ---------------- RISK ANALYSIS ----------------
def calculate_risk(data):
    score = 0
    total = sum(data.values())

    if total > 300:
        score += 2
    if data["Instagram"] > 120 or data["YouTube"] > 120:
        score += 2
    if data["Gaming"] > 180:
        score += 1

    if score <= 2:
        return "Low"
    elif score <= 4:
        return "Medium"
    else:
        return "High"

# ---------------- BUTTON ----------------
st.markdown("## 🔍 Analyze Your Health")

if st.button("Analyze Risk 🚀"):
    risk = calculate_risk(st.session_state.usage)

    if risk == "High":
        st.error("⚠️ High Risk! Reduce screen time")
    elif risk == "Medium":
        st.warning("⚠️ Medium Risk! Stay balanced")
    else:
        st.success("✅ Low Risk! Good job")

# ---------------- INSIGHT ----------------
if sum(st.session_state.usage.values()) > 0:
    max_app = max(st.session_state.usage, key=st.session_state.usage.get)
    st.info(f"📌 Most used app: {max_app}")

    import streamlit as st

    st.set_page_config(page_title="Wellness App", layout="wide")

    st.markdown("""
    <style>
    body {
        background: linear-gradient(135deg, #1f1c2c, #928dab);
        color: white;
    }
    .big-title {
        font-size: 50px;
        text-align: center;
        font-weight: bold;
    }
    .btn {
        display: flex;
        justify-content: center;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown('<p class="big-title">📱 Screen Time Analyzer</p>', unsafe_allow_html=True)

    st.write("### Improve your digital health with smart tracking")

    if st.button("🚀 Go to Dashboard"):
        st.switch_page("pages/1_Dashboard.py")