from json import encoder
from sklearn.calibration import LabelEncoder
from sklearn.preprocessing import OrdinalEncoder
import streamlit as st
from sklearn.linear_model import LogisticRegression
import pandas as pd
from sklearn.model_selection import train_test_split
import joblib
import numpy as np

st.title("Prédiction du niveau d'hydratation")
st.write("Cette application prédit le niveau d'hydratation d'une personne en fonction de divers facteurs.")
st.subheader("Auteur : Lockman Bensalah")

model = joblib.load('water_intake_model.pkl')

def input(Age,Weight_kg,Water_Intake_Liters,Physical_Activity,Weather):
    new_data = np.array([[Age,Weight_kg,Water_Intake_Liters,Physical_Activity,Weather]])
    pred = model.predict(new_data)
    return pred



Age = st.number_input("Âge", min_value=0, max_value=120)
Weight_kg = st.number_input("Poids (kg)", min_value=0, max_value=300)
Water_Intake_Liters = st.number_input("Apport en eau (litres)", min_value=0.0, max_value=10.0)
Physical_Activity = st.number_input("Niveau d'activité physique 0:Low,1:Moderate,2:High",min_value=0, max_value=2)
Weather = st.number_input("Conditions météorologiques 0:Cold,1:Normal,2:Hot", min_value=0, max_value=2)
    
    
if st.button("Prédire le niveau d'hydratation"):
    prediction = input(Age,Weight_kg,Water_Intake_Liters,Physical_Activity,Weather)
    st.write("Si le niveau est 1 alors le niveau d'hydratation est Bon, si 0 alors Mauvais")
    st.write(f"Le niveau d'hydratation prédit est : {prediction}")    


    
    
    







