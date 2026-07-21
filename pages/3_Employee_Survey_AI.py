import re
from collections import Counter
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Employee Survey AI", page_icon="🧠", layout="wide")
st.title("🧠 Employee Feedback Analyzer")

default_text = """I appreciate the learning opportunities and support from my manager.
Communication across departments could be clearer.
The recognition program has improved, but career growth still feels uncertain.
I enjoy the team culture and flexible work environment.
Training is useful, although some courses feel repetitive."""

text = st.text_area("Paste employee comments, one per line", value=default_text, height=260)

positive = {"appreciate","support","improved","enjoy","useful","great","good","excellent",
            "helpful","flexible","opportunity","opportunities","recognition"}
negative = {"uncertain","unclear","repetitive","poor","bad","frustrating","difficult",
            "limited","slow","confusing","problem","problems"}
stop = {"the","and","a","an","to","of","in","is","are","i","my","from","but","could",
        "some","still","has","have","with","for","it","this","that","feel","feels","be",
        "been","was","were","our","we"}

def score(comment):
    words = re.findall(r"[a-zA-Z']+", comment.lower())
    return sum(w in positive for w in words) - sum(w in negative for w in words)

if st.button("Analyze feedback", type="primary"):
    comments = [x.strip() for x in text.splitlines() if x.strip()]
    rows, words = [], []
    for comment in comments:
        s = score(comment)
        label = "Positive" if s > 0 else "Negative" if s < 0 else "Neutral"
        rows.append({"Comment": comment, "Sentiment": label, "Score": s})
        words += [w for w in re.findall(r"[a-zA-Z']+", comment.lower()) if w not in stop and len(w) > 2]

    df = pd.DataFrame(rows)
    counts = df["Sentiment"].value_counts()
    c1, c2, c3 = st.columns(3)
    c1.metric("Comments", len(df))
    c2.metric("Positive share", f"{counts.get('Positive',0)/len(df):.0%}")
    c3.metric("Average score", f"{df['Score'].mean():.2f}")

    st.subheader("Sentiment distribution")
    st.bar_chart(counts)
    top = pd.DataFrame(Counter(words).most_common(10), columns=["Theme","Mentions"])
    st.subheader("Top themes")
    st.dataframe(top, use_container_width=True, hide_index=True)
    st.subheader("Comment-level results")
    st.dataframe(df, use_container_width=True, hide_index=True)
