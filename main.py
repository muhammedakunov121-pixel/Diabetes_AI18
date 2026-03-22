from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import uvicorn

diabetes_app = FastAPI()

model = joblib.load('model (1).pkl')
scaler = joblib.load('scaler (1).pkl')


class SchemaDiabetes(BaseModel):
    Pregnancies: int
    Glucose: float
    BloodPressure: float
    SkinThickness: float
    Insulin: float
    BMI: float
    DiabetesPedigreeFunction: float
    Age: int


@diabetes_app.post('/predict/')
async def predict(diabetes: SchemaDiabetes):
    data = [
        diabetes.Pregnancies,
        diabetes.Glucose,
        diabetes.BloodPressure,
        diabetes.SkinThickness,
        diabetes.Insulin,
        diabetes.BMI,
        diabetes.DiabetesPedigreeFunction,
        diabetes.Age
    ]

    scaled_data = scaler.transform([data])
    pred = model.predict(scaled_data)[0]

    final_pred = 'Positive' if pred == 1 else 'Negative'

    return {'Answer': final_pred}


if __name__ == "__main__":
    uvicorn.run(diabetes_app, host="127.0.0.1", port=8000)