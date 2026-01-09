import streamlit as st

from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")


st.set_page_config(page_title="Fitness AI", layout="centered")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    
if not st.session_state.logged_in:
    st.title("🔐 Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "admin123":
            st.session_state.logged_in = True
            st.success("Login successful")
        else:
            st.error("Invalid credentials")

    st.stop()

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
st.markdown("bmi logic")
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

#cloarie
st.markdown("Calorie")
st.subheader("🔥 Daily Calorie Requirement")

if gender == "Male":
    calories = 24 * weight
else:
    calories = 22 * weight

if goal == "Lose Weight":
    calories -= 500
elif goal == "Gain Muscle":
    calories += 300

st.write(f"Estimated Daily Calories: **{calories} kcal**")
# Workout Plan Logic
st.markdown("Workout Plan Logic")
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
 #Weekly Plan
st.markdown("Weekly Plan")
   
st.subheader("📅 Weekly Workout Plan")

weekly_plan = {
    "Monday": "Cardio + Stretching",
    "Tuesday": "Lower Body",
    "Wednesday": "Yoga / Rest",
    "Thursday": "Upper Body",
    "Friday": "Core Workout",
    "Saturday": "Light Cardio",
    "Sunday": "Rest"
}

for day, plan in weekly_plan.items():
    st.write(f"**{day}:** {plan}")
    
# Diet Plan Logic
st.markdown("Diet Plan Logic")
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

# Progress Chart
import matplotlib.pyplot as plt

st.subheader("📊 Weekly Calories Burn Chart")

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
burn = [300, 400, 200, 450, 350, 250, 100]

fig, ax = plt.subplots()
ax.plot(days, burn)
ax.set_xlabel("Day")
ax.set_ylabel("Calories Burned")

st.pyplot(fig)


# AI Explanation
st.subheader("🤖 AI Explanation")

st.write(f"""
This plan is generated based on your goal **{goal}**, BMI value, and diet preference.
It is designed to be simple, affordable, and suitable for students.
""")
import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

prompt = f"""
User BMI: {bmi}
Goal: {goal}
Diet: {diet}
Create a simple explanation for the fitness plan.
"""

response = openai.ChatCompletion.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": prompt}]
)

st.write(response["choices"][0]["message"]["content"])
