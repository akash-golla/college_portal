import streamlit as st
from recommend import recommend_colleges

st.set_page_config(page_title="College Predictor", layout="wide")

# ================= CUSTOM CSS =================
st.markdown("""
<style>

/* Global background */
.stApp {
    background-color: #F4F6F9;
}

/* Header */
.header {
    background-color: #003366;
    padding: 18px;
    text-align: center;
    color: white;
    font-size: 26px;
    font-weight: 600;
}

.sub-header {
    background-color: #004080;
    padding: 10px;
    text-align: center;
    color: white;
    font-size: 14px;
}

/* Section card */
.section-card {
    background: white;
    padding: 25px;
    border-radius: 6px;
    border: 1px solid #DDE3EA;
    margin-top: 25px;
}

/* Labels */
label {
    font-weight: 600 !important;
    color: #003366 !important;
}

/* Inputs */
.stTextInput input,
.stNumberInput input {
    background-color: white !important;
    color: black !important;
    border: 1px solid #C5CCD6 !important;
    border-radius: 4px !important;
    padding: 8px !important;
}

/* Category Selectbox (First selectbox) */
div[data-baseweb="select"]:nth-of-type(1) {
    background-color: #E6F0FF !important;
    border: 1px solid #003366 !important;
    border-radius: 4px !important;
}

/* Gender Selectbox (Second selectbox) */
div[data-baseweb="select"]:nth-of-type(2) {
    background-color: #E9F7EF !important;
    border: 1px solid #1E8449 !important;
    border-radius: 4px !important;
}

/* Button */
.stButton>button {
    background-color: #003366;
    color: white;
    font-weight: 600;
    border-radius: 4px;
    height: 2.8em;
    width: 100%;
}

.stButton>button:hover {
    background-color: #001F4D;
}
            /* Attractive Center Button */
.stButton>button {
    background: linear-gradient(90deg, #003366, #0059b3);
    color: white;
    font-weight: 700;
    font-size: 18px;
    border-radius: 8px;
    height: 3em;
    width: 100%;
    transition: 0.3s ease-in-out;
}

.stButton>button:hover {
    background: linear-gradient(90deg, #001F4D, #003366);
    transform: scale(1.05);
    box-shadow: 0px 6px 15px rgba(0,0,0,0.3);
}

/* Footer */
.footer {
    margin-top: 60px;
    padding: 25px;
    background-color: #003366;
    color: white;
    text-align: center;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)

# ================= HEADER =================
st.markdown("""
<div style="
    background-color:#003366;
    padding:25px;
    text-align:center;
    color:white;
    font-size:3vw;
    font-weight:800;
    letter-spacing:1px;
">
🎓 College Predictor Portal
</div>
""", unsafe_allow_html=True)
st.markdown('<div class="sub-header">Official Academic Guidance System | Admission Year 2026</div>', unsafe_allow_html=True)

# ================= IMPORTANT NOTICE =================
st.markdown("""
<div style="
background-color:#E6F0FF;
color:#002B5B;
padding:20px;
border-left:6px solid #003366;
border-radius:6px;
margin-top:20px;
">
<strong>📢 Important Notice:</strong><br><br>
This portal provides guidance for engineering college admissions based on entrance exam rank,
category, gender and preference details. Results are indicative and intended
for academic counselling purposes only.
</div>
""", unsafe_allow_html=True)

# ================= FORM SECTION =================


st.markdown(
    '<h3 style="color:black; font-weight:700; margin-top:10px;">📝 Enter Candidate Details</h3>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    rank = st.number_input("🏆 Entrance Exam Rank", min_value=1.0)
    budget = st.number_input("💰 Annual Budget (INR)", min_value=10000.0)
    location = st.text_input("📍 Preferred Location")

with col2:
    category = st.selectbox(
        "📂 Category",
        ["OC", "BC_A", "BC_B", "BC_C", "BC_D", "BC_E", "SC", "ST", "EWS"]
    )

    gender = st.selectbox(
        "👤 Gender",
        ["MALE", "FEMALE", "Others"]
    )

    branch = st.text_input("📘 Preferred Branch")

# Center Button
col_center1, col_center2, col_center3 = st.columns([5,6,1])

with col_center2:
    predict = st.button("🚀 Generate Prediction")



# ================= RESULT =================
# ================= RESULT =================
if predict:
    result = recommend_colleges(rank, budget, location, category, gender, branch)

    st.markdown(
        """
        <h2 style="
            color:#003366;
            font-weight:800;
            text-align:center;
            margin-top:30px;
            margin-bottom:15px;
        ">
        📊 Prediction Result
        </h2>
        """,
        unsafe_allow_html=True
    )

    if not result.empty:
        st.dataframe(result, use_container_width=True)
    else:
        st.warning("No colleges found based on the provided criteria.")

# ================= ABOUT SECTION =================
st.markdown("""
<div style="
background-color:#F0F8FF;
color:#002B5B;
padding:25px;
border-radius:6px;
border:1px solid #BFD7FF;
margin-top:25px;
">
<h3>🏫 About Engineering Education</h3>
Engineering education plays a critical role in technological innovation and national development.
Students should consider accreditation status, faculty quality, placement records,
infrastructure, and affordability before finalising admission decisions.
</div>
""", unsafe_allow_html=True)

# ================= FOOTER =================
st.markdown("""
<div class="footer">
© 2026 College Predictor<br>
All Rights Reserved
</div>
""", unsafe_allow_html=True)