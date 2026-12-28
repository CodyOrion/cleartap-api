from datetime import date
from fastapi import FastAPI, HTTPException, Depends, Response
from sqlalchemy.orm import Session
from uuid import UUID

from app.database import get_db
from app.models import Organization, Plant, ReadingRecord
from app.schemas import (
    OrganizationCreate,
    OrganizationResponse,
    PlantCreate,
    PlantResponse,
    Reading
)

app = FastAPI(
    title="ClearTap API",
    description="Open-source water treatment management for small and rural communities.",
    version="0.1.0"
)

## Organization functions
# Create a new organization
@app.post("/organizations", status_code=201, response_model=OrganizationResponse)
def add_organization(
    organization: OrganizationCreate, 
    db: Session = Depends(get_db)
):
    new_organization = Organization(name=organization.name)

    db.add(new_organization)
    db.commit()
    db.refresh(new_organization)
    
    return new_organization

# Get an organization
@app.get("/organizations/{organization_id}", response_model=OrganizationResponse)
def get_organization(
    organization_id: UUID,
    db: Session = Depends(get_db)
):
    organization = db.get(Organization, organization_id)

    if organization is None:
        raise HTTPException(status_code=404, detail="Organization not found")

    return organization
    
## Plant functions
# Create a new plant
@app.post("/plants", status_code=201, response_model=PlantResponse)
def add_plant(
    plant: PlantCreate, 
    db: Session = Depends(get_db)
):
    organization = db.get(Organization, plant.organization_id)
    if organization is None:
        raise HTTPException(status_code=404, detail="Organization not found")

    new_plant = Plant(name=plant.name, organization_id=plant.organization_id)

    db.add(new_plant)
    db.commit()
    db.refresh(new_plant)

    return new_plant

## Reading functions
# All get functions
@app.get("/plants/{plant_id}", response_model=PlantResponse)
def get_plant(
    plant_id: UUID, 
    db: Session = Depends(get_db)
):
    plant = db.get(Plant, plant_id)

    if plant is None:
        raise HTTPException(status_code=404, detail="Plant not found")

    return plant

@app.get("/plants/{plant_id}/readings/{reading_date}")
def get_reading(plant_id: UUID, reading_date: date, db: Session = Depends(get_db)):
    if db.get(Plant, plant_id) is None:
        raise HTTPException(status_code=404, detail="Plant not found")

    # Retrieve the reading
    record = db.get(ReadingRecord, (plant_id, reading_date))

    if record is None:
        raise HTTPException(status_code=404, detail="Reading not found")

    return record

@app.get("/plants/{plant_id}/readings/{reading_type}/{reading_date}")
def get_reading_by_type(plant_id: UUID, reading_type: str, reading_date: date, db: Session = Depends(get_db)):
    if db.get(Plant, plant_id) is None:
        raise HTTPException(status_code=404, detail="Plant not found")

    # Retrieve the record for that date
    record = db.get(ReadingRecord, (plant_id, reading_date))

    if record is None:
        raise HTTPException(status_code=404, detail="Reading not found")

    if reading_type not in Reading.model_fields:
        raise HTTPException(status_code=404, detail="Reading type not found")

    value = getattr(record, reading_type)

    if value is None:
        raise HTTPException(status_code=404, detail="Measurement not recorded")

    return {reading_type: value}

# Patch/update readings
@app.patch("/plants/{plant_id}/readings/{reading_date}", status_code=200)
def update_reading(
    plant_id: UUID, 
    reading_date: date, 
    reading: Reading, 
    response: Response,
    db: Session = Depends(get_db)
):
    if db.get(Plant, plant_id) is None:
        raise HTTPException(status_code=404, detail="Plant not found")

    updates = reading.model_dump(exclude_unset=True)

    # Reject if no readings are provided
    if not updates:
        raise HTTPException(status_code=422, detail="Provide at least one reading to add/update")

    record = db.get(ReadingRecord, (plant_id, reading_date))
    created = record is None

    # Check if the record exists. If it doesn't, create a new one.
    if created:
        if all(value is None for value in updates.values()):
            raise HTTPException(status_code=422, detail="No reading provided to clear")

        record = ReadingRecord(
            plant_id=plant_id,
            reading_date=reading_date,
        )

        db.add(record)

    for parameter, value in updates.items():
        setattr(record, parameter, value)

    # If the record has no reading values, delete it.
    if all(getattr(record, field) is None for field in Reading.model_fields):
        db.delete(record)
        db.commit()
        return Response(status_code=204)

    db.commit()
    db.refresh(record)

    if created:
        response.status_code = 201

    return record

# Delete readings
@app.delete("/plants/{plant_id}/readings/{reading_date}", status_code=204)
def delete_reading(
    plant_id: UUID, 
    reading_date: date, 
    db: Session = Depends(get_db)
):
    if db.get(Plant, plant_id) is None:
        raise HTTPException(status_code=404, detail="Plant not found")

    # Retrieve the record for that date
    record = db.get(ReadingRecord, (plant_id, reading_date))
    if record is None:
        raise HTTPException(status_code=404, detail="Reading not found")

    db.delete(record)
    db.commit()
    
    return Response(status_code=204)