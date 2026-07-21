import pandas as pd
import streamlit as st

st.set_page_config(page_title="Executive Analytics", page_icon="📊", layout="wide")
st.title("📊 Executive Workforce Analytics")
st.caption("Synthetic organizational health and workforce KPIs.")

df = pd.read_csv("data/workforce_metrics.csv")
units = st.multiselect("Business unit", sorted(df["Business Unit"].unique()),
                       default=sorted(df["Business Unit"].unique()))
filtered = df[df["Business Unit"].isin(units)]
latest = filtered[filtered["Period"] == filtered["Period"].max()]

c1,c2,c3,c4 = st.columns(4)
c1.metric("Engagement", f"{latest['Engagement'].mean():.1f}%")
c2.metric("Training completion", f"{latest['Training Completion'].mean():.1f}%")
c3.metric("Recognition", f"{latest['Recognition'].mean():.1f}%")
c4.metric("Development", f"{latest['Development'].mean():.1f}%")

metric = st.selectbox("Trend metric", ["Engagement","Training Completion","Recognition","Development","KPI Completion"])
st.line_chart(filtered.groupby("Period")[metric].mean())

st.subheader("Latest scorecard")
st.dataframe(latest, use_container_width=True, hide_index=True)
st.info("All values are synthetic and safe for public portfolio use.")
