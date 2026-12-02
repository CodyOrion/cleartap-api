from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from datetime import date

app = FastAPI()
readings: dict[date, dict] = {}

# Our validation model for the waterplant
class Reading(BaseModel):
    turbidity: float | None = Field(default=None, ge=0)
    chlorine_free: float | None = Field(default=None, ge=0)
    chlorine_total: float | None = Field(default=None, ge=0)
    iron: float | None = Field(default=None, ge=0)
    manganese: float | None = Field(default=None, ge=0)


# All get functions
@app.get("/readings/{reading_date}")
def get_reading(reading_date: date):
    if reading_date not in readings:
        raise HTTPException(status_code=404, detail="Reading not found")
    return readings[reading_date]

@app.get("/readings/turbidity/{reading_date}")
def get_turbidity_reading(reading_date: date):
    if reading_date not in readings:
        raise HTTPException(status_code=404, detail="Reading not found")
    if "turbidity" not in readings[reading_date]:
        raise HTTPException(status_code=404, detail="Turbidity reading not found")
    return {"turbidity": readings[reading_date]["turbidity"]}

@app.get("/readings/chlorine_free/{reading_date}")
def get_chlorine_free_reading(reading_date: date):
    if reading_date not in readings:
        raise HTTPException(status_code=404, detail="Reading not found")
    if "chlorine_free" not in readings[reading_date]:
        raise HTTPException(status_code=404, detail="Chlorine free reading not found")
    return {"chlorine_free": readings[reading_date]["chlorine_free"]}

@app.get("/readings/chlorine_total/{reading_date}")
def get_chlorine_total_reading(reading_date: date):
    if reading_date not in readings:
        raise HTTPException(status_code=404, detail="Reading not found")
    if "chlorine_total" not in readings[reading_date]:
        raise HTTPException(status_code=404, detail="Chlorine total reading not found")
    return {"chlorine_total": readings[reading_date]["chlorine_total"]}

@app.get("/readings/iron/{reading_date}")
def get_iron_reading(reading_date: date):
    if reading_date not in readings:
        raise HTTPException(status_code=404, detail="Reading not found")
    if "iron" not in readings[reading_date]:
        raise HTTPException(status_code=404, detail="Iron reading not found")
    return {"iron": readings[reading_date]["iron"]}

@app.get("/readings/manganese/{reading_date}")
def get_manganese_reading(reading_date: date):
    if reading_date not in readings:
        raise HTTPException(status_code=404, detail="Reading not found")
    if "manganese" not in readings[reading_date]:
        raise HTTPException(status_code=404, detail="Manganese reading not found")
    return {"manganese": readings[reading_date]["manganese"]}

# Patch/update readings
@app.patch("/readings/{reading_date}", status_code=200)
def update_reading(reading_date: date, reading: Reading):
    if reading_date not in readings:
        readings[reading_date] = {}

    # Updates the key/value pairs, and the values not set are just left blank.
    readings[reading_date].update(reading.model_dump(exclude_unset=True))
    
    return readings[reading_date]

# Delete readings
@app.delete("/readings/{reading_date}", status_code=204)
def delete_reading(reading_date: date):
    if reading_date not in readings:
        raise HTTPException(status_code=404, detail="Reading not found")
    del readings[reading_date]