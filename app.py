import streamlit as st
import pickle
import numpy as np

model = pickle.load(open("model.pkl", "rb"))

st.title("Student Placement Prediction System")

cgpa = st.number_input("CGPA")
intern = st.number_input("Internships")
proj = st.number_input("Projects")
tech = st.slider("Technical Skill", 1, 5)
comm = st.slider("Communication Skill", 1, 5)
back = st.number_input("Backlogs")
apt = st.number_input("Aptitude Score")

if st.button("Predict"):

    data = np.array([[cgpa, intern, proj, tech, comm, back, apt]])

    prediction = model.predict(data)[0]
    probability = model.predict_proba(data)[0][1]

    st.subheader("Prediction Result")

    if prediction == 1:
        st.success("Student is Likely to be Placed")
    else:
        st.error("Student is Likely NOT to be Placed")

    st.write("Placement Probability: ", round(probability * 100, 2), "%")
    st.progress(int(probability * 100))