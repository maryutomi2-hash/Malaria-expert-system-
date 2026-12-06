import streamlit as st

# MALARIA EXPERT SYSTEM
# UNIVERSITY OF DELTA, AGBOR
# Dept. of Civil Engineering, Faculty of Engineering

st.set_page_config(
    page_title="Malaria Expert System - UNIDEL",
    page_icon="🦟",
    layout="centered"
)

GROUP_MEMBERS = """GROUP MEMBERS:
1. OSAKWE NYEMIKE - ENG2413110
2. OSORDI CHINEDU - ENG2413115
3. OVIOMA WISDOM - ENG2413119
4. OWE FAVOUR - ENG2413121
5. OZOR HENRY - ENG2413126
6. SOLOMON CLEMENT - ENG2413135
7. SUNDAY CHIDERA - ENG2413137
8. UCHEGBUE GODSON - ENG2413145
9. UTOMI MARY - ENG2413155
10. UWAYEMONE ORITSETIMENYIN - ENG2413156
11. WISDOM JEGBEFUME IDUBOR - ENG2412970"""

QUESTIONS = [
    ("STAGE 2: RISK FACTORS", "Were you bitten by mosquito in the last 2 weeks?", 2, "Mosquito bite - main cause"),
    ("STAGE 2: RISK FACTORS", "Do you sleep without mosquito net?", 1, "No net - high risk"),
    ("STAGE 2: RISK FACTORS", "Is there stagnant water / bush near your house?", 1, "Stagnant water - mosquito breeding"),
    ("STAGE 2: RISK FACTORS", "Have you travelled to another town recently?", 1, "Travel history"),
    ("STAGE 2: RISK FACTORS", "Have you had malaria before?", 1, "Previous malaria"),
    ("STAGE 3: MAIN SYMPTOMS", "Do you have fever (hot body)?", 3, "Fever - key symptom"),
    ("STAGE 3: MAIN SYMPTOMS", "Do you have chills / shivering / cold?", 2, "Chills"),
    ("STAGE 3: MAIN SYMPTOMS", "Do you have serious headache?", 1, "Headache"),
    ("STAGE 3: MAIN SYMPTOMS", "Do you feel very tired / weak / dizzy?", 1, "Weakness"),
    ("STAGE 3: MAIN SYMPTOMS", "Do you have joint pain / body pain?", 1, "Body pain"),
    ("STAGE 3: MAIN SYMPTOMS", "Do you feel like vomiting or have you vomited?", 1, "Vomiting"),
    ("STAGE 3: MAIN SYMPTOMS", "Do you sweat too much, especially at night?", 1, "Night sweat"),
    ("STAGE 3: MAIN SYMPTOMS", "Have you lost appetite?", 1, "Loss of appetite"),
    ("STAGE 3: MAIN SYMPTOMS", "Do you have bitter taste for mouth?", 1, "Bitter taste"),
    ("STAGE 3: MAIN SYMPTOMS", "Do you have stomach pain / diarrhoea?", 1, "Stomach pain"),
    ("STAGE 4: SEVERITY CHECK", "Has this sickness lasted more than 3 days?", 2, "Long duration - serious"),
    ("STAGE 4: SEVERITY CHECK", "Is your fever very high?", 2, "High fever"),
    ("STAGE 4: SEVERITY CHECK", "Are you too weak to stand / walk well?", 2, "Severe weakness"),
    ("STAGE 4: SEVERITY CHECK", "Are you vomiting everything you eat / drink?", 2, "Cannot keep food"),
    ("STAGE 4: SEVERITY CHECK", "Do you feel confused or your eyes look yellow?", 2, "Danger sign"),
]

st.markdown("""
<style>
.stApp { background: #F0F7F2; }
.block-container { max-width: 720px; padding-top: 1.2rem; padding-bottom: 2rem; }
.unidel-header {
    background: #0A7A42; color: white; text-align: center;
    padding: 10px 8px; border-radius: 8px; margin-bottom: 14px;
}
.unidel-header .university { font: bold 17px Arial, sans-serif; }
.unidel-header .department { font: 13px Arial, sans-serif; margin-top: 3px; }
.unidel-header .system { font: bold 14px Arial, sans-serif; margin-top: 6px; }
.main-card {
    background: white; padding: 22px 20px; border-radius: 10px;
    border: 1px solid #e7eee9;
}
.stage { color: #0A7A42; font: bold 12px Arial, sans-serif; text-align: center; }
.main-title { color: #0A7A42; font: bold 30px Arial, sans-serif; text-align: center; margin: 8px 0; }
.small-note { color: #555; font: 14px Arial, sans-serif; text-align: center; }
div.stButton > button[kind="primary"] {
    background: #0A7A42; border-color: #0A7A42; color: white;
}
.disclaimer { background: #e8f5e9; padding: 8px; border-radius: 5px; font-size: 11px; text-align: center; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="unidel-header">
  <div class="university">UNIVERSITY OF DELTA, AGBOR</div>
  <div class="department">Dept. of Civil Engineering - Faculty of Engineering</div>
  <div class="system">MALARIA EXPERT SYSTEM | 5-STAGE DIAGNOSIS</div>
</div>
<div class="main-card">
  <div class="stage">UNIVERSITY PROJECT</div>
  <div class="main-title">MALARIA CHECKER</div>
  <div class="small-note">This system will ask you questions step by step. Answer honestly.</div>
</div>
""", unsafe_allow_html=True)

def initialise():
    defaults = {
        "page": "patient",
        "question_index": 0,
        "answers": {},
        "patient_name": "",
        "patient_age": 0,
        "patient_gender": "Male",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

initialise()

def restart():
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.rerun()

def calculate_score():
    return sum(q[2] for i, q in enumerate(QUESTIONS) if st.session_state.answers.get(i) == "YES")

def show_patient_page():
    st.markdown("### Stage 1 of 5: Patient Information")
    with st.form("patient_form"):
        name = st.text_input("Full Name:", value=st.session_state.patient_name)
        age = st.number_input("Age:", min_value=0, max_value=120, value=int(st.session_state.patient_age), step=1)
        gender = st.selectbox("Gender:", ["Male", "Female", "Prefer not to say"],
                              index=["Male", "Female", "Prefer not to say"].index(st.session_state.patient_gender))
        submitted = st.form_submit_button("Continue to Risk Factors", type="primary", use_container_width=True)
    if submitted:
        if not name.strip():
            st.warning("Please enter your name.")
        elif age < 1:
            st.warning("Please enter a valid age.")
        else:
            st.session_state.patient_name = name.strip()
            st.session_state.patient_age = int(age)
            st.session_state.patient_gender = gender
            st.session_state.page = "questions"
            st.session_state.question_index = 0
            st.rerun()

    st.markdown("---")
    st.text(GROUP_MEMBERS)
    st.markdown('<div class="disclaimer">For educational purpose only.</div>', unsafe_allow_html=True)

def show_question_page():
    i = st.session_state.question_index
    if i >= len(QUESTIONS):
        st.session_state.page = "result"
        st.rerun()

    stage, question, points, reason = QUESTIONS[i]
    stage_number = 2 if i < 5 else (3 if i < 15 else 4)
    st.markdown(f'<div class="stage">{stage} | QUESTION {i + 1} OF {len(QUESTIONS)}</div>', unsafe_allow_html=True)
    st.progress(i / len(QUESTIONS))
    st.caption(f"Progress: {int((i / len(QUESTIONS)) * 100)}% completed")
    st.markdown(f"## {question}")

    current_answer = st.session_state.answers.get(i, "NO")
    answer = st.radio("Choose your answer:", ["YES", "NO"],
                      index=0 if current_answer == "YES" else 1,
                      horizontal=True, key=f"answer_{i}")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("‹ Back", use_container_width=True, disabled=(i == 0)):
            st.session_state.question_index -= 1
            st.rerun()
    with col2:
        label = "Finish questions" if i == len(QUESTIONS) - 1 else "Next"
        if st.button(label, type="primary", use_container_width=True):
            st.session_state.answers[i] = answer
            st.session_state.question_index += 1
            st.rerun()

    st.caption(f"Stage {stage_number} of 5")

def show_result_page():
    score = calculate_score()
    if score >= 14:
        title = "HIGH CHANCE - SEVERE RISK"
        color = "#FFCDD2"
        advice = ("1. Go to hospital TODAY, do not wait\\n"
                  "2. Do Malaria Test (RDT / Blood Test)\\n"
                  "3. Tell doctor all symptoms\\n"
                  "4. Drink plenty water, rest\\n"
                  "5. Do NOT self-medicate")
        level = "High"
    elif score >= 8:
        title = "MODERATE CHANCE"
        color = "#FFF9C4"
        advice = ("1. Go for Malaria Test within 24 hours\\n"
                  "2. Monitor temperature every 6 hours\\n"
                  "3. Drink water, rest well\\n"
                  "4. If fever increases, go to hospital")
        level = "Moderate"
    elif score >= 4:
        title = "MILD CHANCE"
        color = "#E8F5E9"
        advice = ("1. May be early malaria or other fever\\n"
                  "2. Rest, drink water\\n"
                  "3. If symptoms continue 2 days, go for test")
        level = "Mild"
    else:
        title = "VERY LOW CHANCE"
        color = "#C8E6C9"
        advice = ("1. Symptoms do not match malaria strongly\\n"
                  "2. Could be stress / typhoid / cold\\n"
                  "3. If fever appears, come back and re-test")
        level = "Low"

    if (st.session_state.patient_age < 5 or st.session_state.patient_age > 60) and score >= 8:
        advice = "SPECIAL: Because of your age, go to hospital IMMEDIATELY.\\n" + advice

    st.markdown('<div class="stage">STAGE 5: FINAL REPORT</div>', unsafe_allow_html=True)
    st.success(f"Hello {st.session_state.patient_name}, Age {st.session_state.patient_age}, {st.session_state.patient_gender}")
    st.markdown(
        f'<div style="background:{color};padding:14px;border-radius:7px;text-align:center;"><b>{title}</b></div>',
        unsafe_allow_html=True
    )
    st.markdown(f"**Total Score: {score} / 30 | Level: {level}**")
    st.markdown("**Why System Decide Like This:**")
    yes_logs = [
        f"YES - {q[1]} (+{q[2]}) - {q[3]}"
        for i, q in enumerate(QUESTIONS)
        if st.session_state.answers.get(i) == "YES"
    ][:6]
    st.info("\\n".join(yes_logs) if yes_logs else "No major symptoms selected.")
    st.markdown("**Doctor's Advice:**")
    st.text(advice)
    st.warning(
        "Educational project only — this score cannot diagnose malaria or determine disease severity. "
        "A malaria test and assessment by a qualified health professional are required. "
        "Seek urgent medical care for confusion, yellow eyes, severe weakness, breathing difficulty, "
        "convulsions, or inability to keep fluids down."
    )
    if st.button("Diagnose Another Person", type="primary", use_container_width=True):
        restart()
    st.caption("University of Delta, Agbor - Civil Engineering - School Project")

if st.session_state.page == "patient":
    show_patient_page()
elif st.session_state.page == "questions":
    show_question_page()
else:
    show_result_page()
