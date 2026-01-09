import streamlit as st

st.title("🏋️ Personalized Workout & Diet Planner")

age = st.number_input("Age", 10, 80)
gender = st.selectbox("Gender", ["Male", "Female"])
height = st.number_input("Height (cm)")
weight = st.number_input("Weight (kg)")
goal = st.selectbox("Goal", ["Lose Weight", "Gain Muscle", "Stay Fit"])
diet = st.selectbox("Diet Preference", ["Veg", "Non-Veg", "Eggetarian"])
budget = st.selectbox("Budget", ["Low", "Medium"])
equipment = st.selectbox("Equipment", ["None", "Dumbbells", "Gym"])
time = st.selectbox("Workout Time", ["20 min", "30 min", "45 min"])

# bmi logic
if height > 0:
    bmi = weight / ((height/100) ** 2)
    st.write(f"### Your BMI: {bmi:.2f}")

    if bmi < 18.5:
        st.write("Status: Underweight")
    elif bmi < 25:
        st.write("Status: Normal")
    else:
        st.write("Status: Overweight")
st.subheader("🏋️ Workout Plan")
# Workout Plan Logic

if goal == "Lose Weight":
    st.write("""
    - Jumping Jacks – 3 sets  
    - Squats – 3 sets  
    - Walking – 30 mins  
    """)
elif goal == "Gain Muscle":
    st.write("""
    - Push-ups – 4 sets  
    - Dumbbell curls – 3 sets  
    - Plank – 1 min  
    """)
else:
    st.write("""
    - Yoga – 20 mins  
    - Stretching – 15 mins  
    """)
# Diet Plan Logic
st.subheader("🥗 Diet Plan")

if diet == "Veg":
    st.write("""
    Breakfast: Oats + Fruits  
    Lunch: Rice + Dal + Veg  
    Dinner: Roti + Sabzi  
    """)
else:
    st.write("""
    Breakfast: Eggs + Toast  
    Lunch: Rice + Chicken  
    Dinner: Roti + Veg  
    """)


# AI Explanation
st.subheader("🤖 AI Explanation")

st.write(f"""
This plan is generated based on your goal **{goal}**, BMI value, and diet preference.
It is designed to be simple, affordable, and suitable for students.
""")
