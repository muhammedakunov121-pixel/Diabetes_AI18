import streamlit as st
import requests

st.title('CryptoBank')
api_url = 'http://127.0.0.1:8000/predict/'

Pregnancies = st.number_input("Pregnancies", min_value=0, step=1, value=0)
Glucose = st.number_input("Glucose", min_value=0, step=1, value=0)
BloodPressure = st.number_input("BloodPressure", min_value=0, step=1, value=0)
SkinThickness = st.number_input("SkinThickness", min_value=0, step=1, value=0)
Insulin = st.number_input("Insulin", min_value=0, step=1, value=0)
BMI = st.number_input("BMI", min_value=0.0, step=0.1, value=0.0)
DiabetesPedigreeFunction = st.number_input("DiabetesPedigreeFunction", min_value=0.0, step=0.01, value=0.0)
Age = st.number_input("Age", min_value=0, step=1, value=0)

diabetes_dict = {
    'Pregnancies': Pregnancies,
    'Glucose': Glucose,
    'BloodPressure':BloodPressure,
    'SkinThickness': SkinThickness,
    'Insulin': Insulin,
    'BMI': BMI,
    'DiabetesPedigreeFunction': DiabetesPedigreeFunction,
    'Age': Age
}

if st.button('Предсказать на диабет'):
    try:
        response = requests.post(api_url, json=diabetes_dict)

        if response.status_code == 200:
            result = response.json()
            st.success(f"Результат: **{result['Answer']}**")
        else:
            st.error(f"Ошибка API: {response.status_code}")
            st.json(response.json())
    except Exception as e:
        st.error(f'Сервер FastAPI не отвечает. Ошибка: {e}')
