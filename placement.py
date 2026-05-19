
import streamlit as st
import pandas as pd

# Load dataset
df = pd.read_csv(r"C:\Users\ARAVINDHAN\Downloads\placement_prediction.csv")

# Normalize column names
df.columns = df.columns.str.strip().str.lower()

# ✅ KPIs
total_candidates = df.shape[0]
placement_rate = (df['status'].mean() * 100).round(2)   # status: 1 = placed, 0 = not placed
job_acceptance_rate = (df['status'].sum() / len(df)) * 100   # same flag used for acceptance

# 🚀 Streamlit Dashboard
st.markdown("<h1 style='text-align: center;'>📊 Candidate Placement Dashboard</h1>", unsafe_allow_html=True)


page_bg_img = '''
<style>
[data-testid="stAppViewContainer"] {
    background-image: url("https://humanresourcesonline-assets.b-cdn.net/images/hr-sg/content-images/priya_oct_2022_tafeptalks_fairhiring_shortlisting_interview_shutterstock.jpg")
}
</style>
'''

st.markdown(page_bg_img, unsafe_allow_html=True)


col1, col2, col3 = st.columns(3)
col1.metric("Total Candidates", total_candidates)
col2.metric("Placement Rate (%)", f"{placement_rate}%")
col3.metric("Job Acceptance Rate (%)", f"{job_acceptance_rate:.2f}%")


col4,col5,col6 = st.columns(3)
# ✅ Average Interview Score
if 'interviewscore' in df.columns:
    avg_interview_score = df['interviewscore'].mean().round(2)
else:
    avg_interview_score = None

if avg_interview_score is not None:
    col4.metric("Average Interview Score", avg_interview_score)
else:
    st.warning("⚠️ Column 'interviewscore' not found in dataset")

# ✅ Average Skills Match %
if 'skills_match_percentage' in df.columns:
    avg_skills_match = df['skills_match_percentage'].mean().round(2)
else:
    avg_skills_match = None

if avg_skills_match is not None:
    col5.metric("Average Skills Match %", f"{avg_skills_match}%")
else:
    st.warning("⚠️ Column 'skillsmatchpercent' not found in dataset")


# ✅ Offer Dropout Rate
offer_dropout_rate = (df['status'].value_counts(normalize=True).get(0, 0) * 100).round(2)

col6.metric("Offer Dropout Rate", f"{offer_dropout_rate}%")





# ✅ Define High-Risk Criteria
if 'interviewscore' in df.columns and 'skills_match_percentage' in df.columns:
    df['high_risk_flag'] = ((df['interviewscore'] < 40) | (df['skills_match_percentage'] < 50)).astype(int)
    high_risk_pct = (df['high_risk_flag'].mean() * 100).round(2)
else:
    high_risk_pct = None


if high_risk_pct is not None:
    st.metric("High-Risk Candidate %", f"{high_risk_pct}%")
else:
    st.warning("⚠️ Columns for interview score and skills match not found in dataset")
