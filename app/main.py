from fastapi import FastAPI
from pydantic import BaseModel, Field
from datetime import date

app = FastAPI()
readings = []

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


# All post functions
@app.post("/readings", status_code=201)
def create_reading(reading: Reading):
    readings.append(reading)
    return reading

@app.post("/readings/turbidity", status_code=201)
def post_turbidity_reading(reading: Reading):
    readings.append(reading)
    return reading

@app.post("/readings/chlorine_free", status_code=201)
def post_chlorine_free_reading(reading: Reading):
    readings.append(reading)
    return reading

@app.post("/readings/chlorine_total", status_code=201)
def post_chlorine_total_reading(reading: Reading):
    readings.append(reading)
    return reading

@app.post("/readings/iron", status_code=201)
def post_iron_reading(reading: Reading):
    readings.append(reading)
    return reading

@app.post("/readings/manganese", status_code=201)
def post_manganese_reading(reading: Reading):
    readings.append(reading)
    return reading