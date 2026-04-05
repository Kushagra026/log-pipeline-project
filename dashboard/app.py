import streamlit as st
import pandas as pd
import os
import subprocess
from streamlit_autorefresh import st_autorefresh

# Auto refresh every 3 seconds
st_autorefresh(interval=3000, key="refresh")

# Auto process logs
subprocess.run(["python", "scripts/process_logs.py"])

# Page config
st.set_page_config(page_title="Cloud Log Dashboard", layout="wide")

# Custom UI
st.markdown("""
<style>
body { background-color: #0E1117; }
.stMetric { background-color: #1c1f26; padding: 10px; border-radius: 10px; }
</style>
""", unsafe_allow_html=True)

st.title("🚀 Real-Time Cloud Log Dashboard")

file_path = "data/processed_logs.csv"

if not os.path.exists(file_path):
    st.error("Run generator first!")
else:
    df = pd.read_csv(file_path)

    if df.empty:
        st.warning("No data yet...")
    else:
        df["timestamp"] = pd.to_datetime(df["timestamp"])

        # Sidebar filter
        st.sidebar.header("Filters")
        level_filter = st.sidebar.multiselect(
            "Log Level",
            df["level"].unique(),
            default=df["level"].unique()
        )

        filtered_df = df[df["level"].isin(level_filter)]

        # Metrics
        col1, col2 = st.columns(2)
        col1.metric("Total Logs", len(filtered_df))
        col2.metric("Errors", len(filtered_df[filtered_df["level"] == "ERROR"]))

        # Time series
        st.subheader("📈 Activity Over Time")
        activity = filtered_df.groupby(filtered_df["timestamp"].dt.floor("min")).size()
        st.line_chart(activity)

        # Error trend
        st.subheader("🚨 Error Trend")
        error_df = filtered_df[filtered_df["level"] == "ERROR"]
        error_trend = error_df.groupby(error_df["timestamp"].dt.floor("min")).size()
        st.line_chart(error_trend)

        # Alert system
        recent_time = pd.Timestamp.now() - pd.Timedelta(seconds=30)
        recent_errors = filtered_df[
            (filtered_df["timestamp"] > recent_time) &
            (filtered_df["level"] == "ERROR")
        ]

        if len(recent_errors) > 5:
            st.error(f"🚨 High error rate! ({len(recent_errors)} errors in 30s)")

        # Anomaly detection
        st.subheader("🤖 Anomaly Detection")
        rolling_mean = activity.rolling(window=5).mean()

        if len(activity) > 5:
            latest = activity.iloc[-1]
            avg = rolling_mean.iloc[-1]

            if latest > avg * 2:
                st.warning("⚠️ Unusual spike detected!")

        # Data
        st.subheader("📄 Live Logs")
        st.dataframe(filtered_df.tail(20))