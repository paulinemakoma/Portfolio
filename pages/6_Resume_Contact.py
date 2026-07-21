import streamlit as st


st.set_page_config(page_title="Resume & Contact", page_icon="📄", layout="wide")
st.title("📄 Resume & Contact")

st.subheader("Professional Summary")
st.write("""
Data science professional with 6+ years of experience applying statistical modeling,
machine learning, and NLP to analyze structured and unstructured data, uncover actionable
insights, and support strategic decision-making.
""")

st.subheader("Education")
st.markdown("""
**Master of Science in Data Science**  
University of Utah — Expected Spring 2027

**Bachelor of Science in Statistics**  
University of Utah — Spring 2023
""")

st.subheader("Contact")
st.markdown("""
- **Location:** Salt Lake City, Utah
- **LinkedIn:** https://www.linkedin.com/in/pauline-makoma
- **GitHub:** https://github.com/paulinemakoma
- **Email:** paulinemakoma@outlook.com
""")
