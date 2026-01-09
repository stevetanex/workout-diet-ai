import streamlit as st
import os
import matplotlib.pyplot as plt
from openai import OpenAI

# ---------------- CONFIG ----------------
st.set_page_config(page_title="Fitness AI", layout="centered")

# ---------------- LOGIN ----------------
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

# ---------------- MAIN APP ----------------
st.title("🏋️ Personalized Workout & Diet Planner")

age = st.number_input("Age", 10, 80)
gender = st.selectbox("Gender", ["Male", "Female"])
height = st.number_input("Height (cm)", min_value=1)
weight = st.number_input("Weight (kg)", min_value=1)
goal = st.selectbox("Goal", ["Lose Weight", "Gain Muscle", "Stay Fit"])
diet = st.selectbox("Diet Preference", ["Veg", "Non-Veg", "Eggetarian"])
budget = st.selectbox("Budget", ["Low", "Medium"])
equipment = st.selectbox("Equipment", ["None", "Dumbbells", "Gym"])
time = st.selectbox("Workout Time", ["20 min", "30 min", "45 min"])

# ---------------- BMI ----------------
bmi = weight / ((height / 100) ** 2)
st.subheader("📏 BMI Analysis")
st.write(f"**Your BMI:** {bmi:.2f}")

if bmi < 18.5:
    st.info("Status: Underweight")
elif bmi < 25:
    st.success("Status: Normal")
else:
    st.warning("Status: Overweight")

# ---------------- CALORIES ----------------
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

# ---------------- WORKOUT ----------------
st.subheader("🏋️ Workout Plan")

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

# ---------------- WEEKLY PLAN ----------------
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

# ---------------- DIET ----------------
st.subheader("🥗 Diet Plan")

if diet == "Veg":
    st.write("""
    Breakfast: Oats + Fruits  
    Lunch: Rice + Dal + Vegetables  
    Dinner: Roti + Sabzi  
    """)
else:
    st.write("""
    Breakfast: Eggs + Toast  
    Lunch: Rice + Chicken  
    Dinner: Roti + Vegetables  
    """)

# ---------------- CHART ----------------
st.subheader("📊 Weekly Calories Burn Chart")

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
burn = [300, 400, 200, 450, 350, 250, 100]

fig, ax = plt.subplots()
ax.plot(days, burn)
ax.set_xlabel("Day")
ax.set_ylabel("Calories Burned")

st.pyplot(fig)

# ---------------- AI EXPLANATION ----------------
st.subheader("🤖 AI Explanation")

api_key = st.secrets.get("OPENAI_API_KEY", None)

if api_key:
    client = OpenAI(api_key=api_key)

    prompt = f"""
    User BMI: {bmi:.2f}
    Goal: {goal}
    Diet Preference: {diet}

    Explain the fitness and diet plan in simple student-friendly language.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    st.write(response.choices[0].message.content)
else:
    st.warning("AI explanation unavailable (API key not set)")
