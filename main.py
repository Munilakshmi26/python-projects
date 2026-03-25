from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Transaction(BaseModel):
    user_id: int
    amount: float
    location: str

def check_fraud(transaction):
    if transaction.amount > 5000:
        return "Rejected: High amount"
    if transaction.location.lower() != "india":
        return "Rejected: Location issue"
    return "Approved"

@app.get("/")
def home():
    return {"message": "API running"}

@app.post("/transaction")
def process(transaction: Transaction):
    return {"result": check_fraud(transaction)}