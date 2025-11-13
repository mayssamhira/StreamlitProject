#import module
import streamlit as st
import pandas as pd
import numpy as np

st.header("BMI Calculator")
st.write("Calculate your body mass index (BMI) to determine if you're underweight, normal weight, overweight, or obese.")

#input fields for weight and height
weight = st.number_input("Enter your weight (kg):")

ratio_unit = st.selectbox("Select ratio unit:", ("Centimeters", "Meters","Feet"))

if ratio_unit=="Centimeters":
    height = st.number_input("Centimeters", min_value=0.0)
    if height>0:
        bmi = weight / ((height/100) ** 2)

elif ratio_unit=="Meters":
    height = st.number_input("Meters", min_value=0.0)
    if height > 0:
        bmi = weight / (height ** 2)

else:
    height = st.number_input("Feet", min_value=0.0)
    if height > 0:
        bmi = weight / ((height * 0.3048) ** 2)


#calculate bmi when the button is clicked
if st.button("Calculate BMI"):

    if bmi is not None:
      st.text(f"Your BMI Index is {bmi:.2f}")

   #interpret bmi index
      if bmi < 16:
          st.error("Extremely Underweight")
      elif bmi < 18.5:
          st.warning("Underweight")
      elif bmi < 25:
          st.success("Normal")
      elif bmi < 30:
          st.warning("Overweight")
      else:
          st.error("Extremely Overweight")
    else:
      st.warning("Please enter valid weight and height before calculating BMI.")
