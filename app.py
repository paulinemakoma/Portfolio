import streamlit as st

st.set_page_config(
    page_title="Pauline Makoma | Data Science Portfolio",
    page_icon="📊",
    layout="wide",
)

st.markdown("""
<style>
.block-container {max-width: 1100px; padding-top: 2rem;}
.hero h1 {font-size: 3.2rem; margin-bottom: .25rem;}
.hero p {font-size: 1.15rem; max-width: 780px; line-height: 1.65;}
.card {border:1px solid rgba(128,128,128,.25); border-radius:16px; padding:1.2rem; min-height:220px;}
.pill {display:inline-block; border:1px solid rgba(128,128,128,.35); border-radius:999px; padding:.35rem .7rem; margin:.2rem;}
</style>
""", unsafe_allow_html=True)

st.sidebar.title("Pauline Makoma")
st.sidebar.caption("Data Science • Machine Learning • NLP")
st.sidebar.write("Use the pages above to explore the interactive projects.")

st.markdown("""
<div class="hero">
<h1>Hi, I'm Pauline Makoma.</h1>
<p>I build machine learning, NLP, and analytics solutions that turn complex data into actionable decisions.</p>
</div>
""", unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)
c1.metric("Years in Analytics", "6+")
c2.metric("Core Focus", "ML & NLP")
c3.metric("Location", "Salt Lake City")

st.subheader("Core Skills")
skills = ["Python","SQL","R","Scikit-learn","NLP","TF-IDF","Embeddings",
          "Predictive Modeling","Power BI","Statistical Analysis","APIs","Git"]
st.markdown("".join([f'<span class="pill">{s}</span>' for s in skills]), unsafe_allow_html=True)

st.divider()
st.header("Featured Projects")

a, b = st.columns(2)
with a:
    st.markdown("""<div class="card"><h3>💰 Salary Prediction with NLP</h3>
    <p>Predict salary estimates from job descriptions using TF-IDF, structured features, and regression models.</p>
    <p><b>Methods:</b> Linear Regression, Random Forest, XGBoost, feature engineering, cross-validation.</p></div>""",
    unsafe_allow_html=True)
with b:
    st.markdown("""<div class="card"><h3>🧠 Employee Feedback Analyzer</h3>
    <p>Analyze employee comments using sentiment analysis, topic extraction, and text analytics.</p>
    <p><b>Output:</b> sentiment trends, key themes, and executive-ready summaries.</p></div>""",
    unsafe_allow_html=True)

a, b = st.columns(2)
with a:
    st.markdown("""<div class="card"><h3>🤖 Robotics Motion Planning</h3>
    <p>Visualize A* pathfinding and obstacle avoidance on a two-dimensional grid.</p>
    <p><b>Concepts:</b> graph search, path cost, collision avoidance, optimization.</p></div>""",
    unsafe_allow_html=True)
with b:
    st.markdown("""<div class="card"><h3>📊 Executive Analytics Dashboard</h3>
    <p>Interactive workforce scorecard with engagement, recognition, development, and KPI metrics.</p>
    <p><b>Focus:</b> business storytelling and decision support.</p></div>""",
    unsafe_allow_html=True)

st.info("Use the sidebar to open each project.")
