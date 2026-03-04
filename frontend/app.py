import streamlit as st
import requests
import time
import pandas as pd

st.set_page_config(
    page_title="QueueSense AI",
    page_icon="⏳",
    layout="wide"
)

# Custom styling
st.markdown("""
<style>
.big-font {
    font-size:28px !important;
    font-weight: bold;
}
.metric-box {
    background-color:#1f2937;
    padding:20px;
    border-radius:15px;
    text-align:center;
}
</style>
""", unsafe_allow_html=True)

st.title("🍽️ QueueSense AI")
st.subheader("Real-Time Smart Queue Prediction System")

placeholder = st.empty()
history = []

while True:
    try:
        response = requests.get("http://127.0.0.1:8000/queue")
        data = response.json()

        history.append(data["people_in_queue"])
        if len(history) > 20:
            history.pop(0)

        with placeholder.container():

            col1, col2, col3 = st.columns(3)

            col1.metric("👥 People in Queue", data["people_in_queue"])
            col2.metric("⚡ Service Rate (per min)", data["service_rate_per_minute"])
            col3.metric("⏳ Predicted Wait Time (min)", data["predicted_waiting_time_minutes"])

            st.markdown("### Queue Trend")
            df = pd.DataFrame(history, columns=["Queue Count"])
            st.line_chart(df)

            st.progress(min(data["people_in_queue"] / 50, 1.0))

    except:
        st.error("Backend not connected")

    time.sleep(5)