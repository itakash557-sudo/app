import streamlit as st
import requests
import matplotlib.pyplot as plt

st.title("📊 Live Usage Data")

# Fetch from backend
response = requests.get("http://localhost:8000/data")
data = response.json()

if not data:
    st.warning("No data yet")
else:
    labels = list(data.keys())
    times = [t / 60 for t in data.values()]

    for app, t in zip(labels, times):
        st.write(f"{app}: {round(t,2)} min")

    fig, ax = plt.subplots()
    ax.pie(times, labels=labels, autopct='%1.1f%%')
    ax.set_title("Usage Distribution")

    st.pyplot(fig)