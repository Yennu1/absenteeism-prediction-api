from fastapi import FastAPI


from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

app = FastAPI()
model = joblib.load("model.joblib")

class Absence(BaseModel):
    reason: int
    transport_expense: int
    distance: int
    age: int
    workload: float
    bmi: int
    education: int
    children: int
    pets: int

@app.get("/")
def home():
    return {"message": "Absenteeism API is running"}

@app.post("/predict")
def predict(a: Absence):
    row = pd.DataFrame([{
        "Reason for Absence": a.reason,
        "Transportation Expense": a.transport_expense,
        "Distance to Work": a.distance,
        "Age": a.age,
        "Daily Work Load Average": a.workload,
        "Body Mass Index": a.bmi,
        "Education": a.education,
        "Children": a.children,
        "Pets": a.pets,
    }])
    answer = int(model.predict(row)[0])
    return {"full_day": answer, "meaning": "Full day" if answer == 1 else "Short"}