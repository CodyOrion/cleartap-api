from fastapi import FastAPI
from pydantic import BaseModel, Field
from datetime import date

app = FastAPI()
readings = []

# Our validation model for the waterplant
class Reading(BaseModel):
    date: date
    turbidity: float = Field(ge=0, le=5)
    free: float = Field(ge=0, le=5)
    total: float = Field(ge=0, le=5)
    iron: float = Field(ge=0, le=5)
    manganese: float = Field(ge=0, le=5)


# All get functions
@app.get("/readings")
def get_reading():
    return {"message": "All readings for the day"}

@app.get("/readings/turbidity")
def get_turbidity_reading():
    return {"message": "Turbidity reading for the day"}

@app.get("/readings/chlorine_free")
def get_chlorine_free_reading():
    return {"message": "Chlorine free reading for the day"}

@app.get("/readings/chlorine_total")
def get_chlorine_total_reading():
    return {"message": "Chlorine total reading for the day"}

@app.get("/readings/iron")
def get_iron_reading():
    return {"message": "Iron reading for the day"}

@app.get("/readings/manganese")
def get_manganese_reading():
    return {"message": "Manganese reading for the day"}


# Post readings
@app.post("/readings", status_code=201)
def create_reading(reading: Reading):
    readings.append(reading)
    return reading

# Patch/update readings
@app.patch("/readings", status_code=200)
def update_reading(reading: Reading):
    return reading