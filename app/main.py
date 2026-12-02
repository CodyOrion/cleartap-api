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

@app.get("/readings/{reading_type}/{reading_date}")
def get_reading_by_type(reading_type: str, reading_date: date):
    if reading_date not in readings:
        raise HTTPException(status_code=404, detail="Reading not found")
    if reading_type not in readings[reading_date]:
        raise HTTPException(status_code=404, detail=f"{reading_type} reading not found")
    return {reading_type: readings[reading_date][reading_type]}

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