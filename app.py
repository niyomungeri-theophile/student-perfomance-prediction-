import streamlit as st
import pandas as pd
import joblib
import os

# Check current folder and files
st.write("Current Folder Files:", os.listdir("."))

# Load ML model (optional backup)
model = joblib.load("student_status.pkl")

# Show image above title with caption
st.image("theo.png", caption="Student Theo", use_column_width=True)

# Title
st.markdown("<h1 style='text-align: center; color: #2E86C1;'>🎓 Student Status Prediction</h1>", unsafe_allow_html=True)
st.write("Enter student details below and check the predicted status.")

# Input layout in columns
col1, col2 = st.columns(2)
with col1:
    attendance = st.number_input("📊 Attendance (%)", 0, 100, 50)
    performance = st.number_input("📈 Performance (%)", 0, 100, 50)
with col2:
    discipline = st.number_input("📝 Discipline (%)", 0, 100, 50)
    exam_marks = st.number_input("🧪 Exam Marks", 0, 100, 50)

# Prediction button
if st.button("🔍 Predict Status"):
    # RULE-BASED CONDITIONS
    if (discipline < 40 and exam_marks < 50) or (attendance < 40 or performance < 40):
        result = "❌ FAIL"
        color = "red"
        message = "Student performance is poor. Needs improvement!"
    elif 50 <= discipline < 70 and 50 <= exam_marks < 70:
        result = "⚠️ MIDDLE"
        color = "orange"
        message = "Student is average. Encourage more effort."
    elif discipline >= 70 and exam_marks >= 70:
        result = "✅ HIGH"
        color = "green"
        message = "Excellent performance! Keep it up."
    else:
        # Use ML model if rules don’t decide
        X = pd.DataFrame([[attendance, performance, discipline, exam_marks]],
                         columns=["Attendance", "Performance", "Discipline", "Exam Marks"])
        result = model.predict(X)[0]
        color = "#34495E"
        message = "Predicted by AI model."

    # Display nicely
    st.markdown(f"<h2 style='text-align: center; color:{color};'>🎯 Predicted Status: {result}</h2>", unsafe_allow_html=True)
    st.info(message)
