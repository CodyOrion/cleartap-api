from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, ConfigDict, Field
from datetime import date
from uuid import UUID, uuid4

app = FastAPI()

plants: dict[UUID, str] = {}
readings: dict[UUID, dict[date, dict[str, float]]] = {}

class Plant(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1)

class Reading(BaseModel):
    model_config = ConfigDict(extra="forbid")

    turbidity: float | None = Field(default=None, ge=0)
    chlorine_free: float | None = Field(default=None, ge=0)
    chlorine_total: float | None = Field(default=None, ge=0)
    iron: float | None = Field(default=None, ge=0)
    manganese: float | None = Field(default=None, ge=0)

## Plant functions
# Create a new plant
@app.post("/plants", status_code=201)
def add_plant(plant: Plant):
    plant_id = uuid4()
    plants[plant_id] = plant.name
    readings[plant_id] = {}
    return {"id": plant_id, "name": plant.name}

## Reading functions
# All get functions
@app.get("/plants/{plant_id}/readings/{reading_date}")
def get_reading(plant_id: UUID, reading_date: date):
    if plant_id not in plants:
        raise HTTPException(status_code=404, detail="Plant not found")
    if reading_date not in readings[plant_id]:
        raise HTTPException(status_code=404, detail="Reading not found")
    return readings[plant_id][reading_date]

@app.get("/plants/{plant_id}/readings/{reading_type}/{reading_date}")
def get_reading_by_type(plant_id: UUID, reading_type: str, reading_date: date):
    if plant_id not in plants:
        raise HTTPException(status_code=404, detail="Plant not found")
    if reading_date not in readings[plant_id]:
        raise HTTPException(status_code=404, detail="Reading not found")
    if reading_type not in readings[plant_id][reading_date]:
        raise HTTPException(status_code=404, detail=f"{reading_type} reading not found")
    return {reading_type: readings[plant_id][reading_date][reading_type]}

# Patch/update readings
@app.patch("/plants/{plant_id}/readings/{reading_date}", status_code=200)
def update_reading(plant_id: UUID, reading_date: date, reading: Reading, response: Response):
    if plant_id not in plants:
        raise HTTPException(status_code=404, detail="Plant not found")

    updates = reading.model_dump(exclude_unset=True)

    # Reject if no readings are provided
    if not updates:
        raise HTTPException(status_code=422, detail="Provide at least one reading to add/update")

    # Create a reading when there is only an actual value to set
    created = reading_date not in readings[plant_id]
    if created:
        if all(value is None for value in updates.values()):
            raise HTTPException(status_code=422, detail="No reading provided to clear")
        readings[plant_id][reading_date] = {}

    # Clear fields if given none, otherwise update the reading with the new value
    current_reading = readings[plant_id][reading_date]
    for parameter, value in updates.items():
        if value is None:
            current_reading.pop(parameter, None)
        else:
            current_reading[parameter] = value

    # If the reading is now empty, delete it and return a 204 response
    if not current_reading:
        del readings[plant_id][reading_date]
        return Response(status_code=204)

    if created:
        response.status_code = 201

    # Otherwise, just return the updated reading
    return readings[plant_id][reading_date]

# Delete readings
@app.delete("/plants/{plant_id}/readings/{reading_date}", status_code=204)
def delete_reading(plant_id: UUID, reading_date: date):
    if plant_id not in plants:
        raise HTTPException(status_code=404, detail="Plant not found")
    if reading_date not in readings[plant_id]:
        raise HTTPException(status_code=404, detail="Reading not found")
    del readings[plant_id][reading_date]