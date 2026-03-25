from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Storage
vehicles = []

# Model
class Vehicle(BaseModel):
    vehicle_id: int
    latitude: float
    longitude: float
    speed: float

# Home
@app.get("/")
def home():
    return {"message": "IoT Fleet Tracking Running"}

# Add vehicle data
@app.post("/update_location")
def update_location(vehicle: Vehicle):
    vehicles.append(vehicle)
    
    # Alert condition
    if vehicle.speed > 100:
        return {"alert": "Over Speed!", "data": vehicle}
    
    return {"message": "Location updated"}

# View all vehicles
@app.get("/vehicles")
def get_vehicles():
    return vehicles