import streamlit as st

st.title("📚 Assignment Tracker")

assignment = st.text_input("Assignment Name")
deadline = st.date_input("Deadline")

if st.button("Add Assignment"):
    st.success(f"{assignment} added!")