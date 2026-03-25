from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# In-memory storage
patients = []

# Model
class Patient(BaseModel):
    name: str
    age: int
    disease: str

# Home
@app.get("/")
def home():
    return {"message": "Healthcare System Running"}

# Add patient
@app.post("/add_patient")
def add_patient(patient: Patient):
    patients.append(patient)
    return {"message": "Patient added successfully"}

# View patients
@app.get("/patients")
def get_patients():
    return patients
    