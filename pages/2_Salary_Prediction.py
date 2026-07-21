import re
import streamlit as st

st.set_page_config(page_title="Salary Prediction", page_icon="💰", layout="wide")
st.title("💰 Salary Prediction Using NLP")
st.caption("Interactive prototype for a salary prediction application.")

st.write("""
The original project used TF-IDF, structured features, and machine learning models.
This portable starter version uses an explainable heuristic until you add your trained model.
""")

description = st.text_area("Paste a job description", height=250)
location = st.selectbox("Location market", [
    "Salt Lake City", "Remote / National", "San Francisco Bay Area", "New York City"
])
years = st.slider("Years of relevant experience", 0, 15, 5)

weights = {
    "python": 5000, "sql": 4000, "machine learning": 7000, "nlp": 7000,
    "natural language processing": 7000, "llm": 8000, "generative ai": 8000,
    "spark": 5000, "aws": 5000, "azure": 5000, "gcp": 5000,
    "xgboost": 3500, "pytorch": 6000, "tensorflow": 6000,
}
markets = {
    "Salt Lake City": 0, "Remote / National": 12000,
    "San Francisco Bay Area": 45000, "New York City": 35000,
}

if st.button("Estimate salary", type="primary"):
    if not description.strip():
        st.warning("Enter a job description first.")
    else:
        text = description.lower()
        estimate = 85000 + years * 4500 + markets[location]
        matched = []
        for skill, value in weights.items():
            if re.search(rf"\b{re.escape(skill)}\b", text):
                estimate += value
                matched.append(skill)
        if any(x in text for x in ["senior", "lead", "staff", "principal"]):
            estimate += 18000

        low, high = int(estimate * .92), int(estimate * 1.08)
        c1, c2, c3 = st.columns(3)
        c1.metric("Estimated midpoint", f"${estimate:,.0f}")
        c2.metric("Estimated range", f"${low:,.0f}–${high:,.0f}")
        c3.metric("Skills detected", len(set(matched)))
        st.write("Detected skills:", ", ".join(sorted(set(matched))) or "None")

st.divider()
st.subheader("Connect your trained model")
st.code("""
import joblib
model = joblib.load("models/salary_pipeline.joblib")
prediction = model.predict([description])[0]
""", language="python")
