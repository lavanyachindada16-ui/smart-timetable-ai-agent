import streamlit as st
import pandas as pd

st.set_page_config(page_title="Smart Timetable Assistant", layout="wide")

st.title("📅 Smart Timetable Assistant")

st.subheader("Add Class")

course = st.text_input("Course Name")
day = st.selectbox("Day", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])
time = st.text_input("Time")

if st.button("Add Class"):
    st.success(f"{course} added successfully!")

st.subheader("Sample Timetable")

data = {
    "Course": ["Math", "Physics", "Chemistry"],
    "Day": ["Monday", "Tuesday", "Wednesday"],
    "Time": ["9:00 AM", "11:00 AM", "2:00 PM"]
}

st.table(pd.DataFrame(data))