import streamlit as st

st.title("📊 Grade Calculator (1-7 scale)")

# Inputs
score = st.number_input("Enter your score:", min_value=0.0, step=0.5)
total = st.number_input("Enter the total possible marks:", min_value=1.0, step=0.5)

if total > 0:
    percentage = (score / total) * 100
    
    # Grade logic
    if percentage >= 85:
        grade = 7
    elif percentage >= 70:
        grade = 6
    elif percentage >= 55:
        grade = 5
    elif percentage >= 40:
        grade = 4
    elif percentage >= 25:
        grade = 3
    elif percentage >= 10:
        grade = 2
    else:
        grade = 1

    st.success(f"Your percentage: {percentage:.1f}%")
    st.info(f"Your grade (1-7): {grade}")