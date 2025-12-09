import streamlit as st

def calculate_bmr(age, weight, height):
    bmr = 10 * weight + 6.25 * height - 5 * age + 5
    return bmr

def activity_multiplier(level):
    level = level.lower()
    if level == "low":
        return 1.2
    elif level == "medium":
        return 1.55
    elif level == "high":
        return 1.9
    else:
        return 1.2

def suggestion(calories):
    lose = calories - 500
    gain = calories + 500
    return lose, gain

st.title("Daily Calorie Needs Calculator ")
st.write("Calculate your daily calories based on age, weight, height, and activity level.")

age = st.number_input("Enter your age (years):", min_value=1, max_value=120, value=25)
weight = st.number_input("Enter your weight (kg):", min_value=1.0, max_value=300.0, value=70.0)
height = st.number_input("Enter your height (cm):", min_value=50.0, max_value=250.0, value=170.0)
level = st.selectbox("Select activity level:", ["Low", "Medium", "High"])

if st.button("Calculate"):
    bmr = calculate_bmr(age, weight, height)
    daily_cal = bmr * activity_multiplier(level)
    lose, gain = suggestion(daily_cal)
    
    st.write("---")
    st.success(f" Your daily calorie need: **{daily_cal:.2f} calories**")
    st.info(f"To lose weight: **{lose:.2f} calories/day**")
    st.warning(f"To gain weight: **{gain:.2f} calories/day**")
    st.write("---")
