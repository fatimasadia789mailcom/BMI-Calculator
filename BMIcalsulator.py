import streamlit as st

st.title("BMI Calculator")

height = st.number_input("Enter your height in centimeters", min_value=0.0)
weight = st.number_input("Enter your weight in kg", min_value=0.0)

if height > 0 and weight > 0:
    height_in_meters = height / 100
    bmi = weight / (height_in_meters ** 2)
    st.write(f"Your Body Mass Index is: {bmi:.2f}")

    if bmi <= 16:
        st.write("You are severely underweight")
    elif bmi <= 18.5:
        st.write("You are underweight")
    elif bmi <= 25:
        st.write("You are Healthy")
    elif bmi <= 30:
        st.write("You are overweight")
    else:
        st.write("You are severely overweight")
else:
    st.write("Enter valid details")