from uuid import UUID
from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Plant, ReadingRecord
from app.schemas import Reading

router = APIRouter(
    prefix="/plants/{plant_id}/readings",
    tags=["Readings"]
)

@router.get("/{reading_date}")
def get_reading(plant_id: UUID, reading_date: date, db: Session = Depends(get_db)):
    if db.get(Plant, plant_id) is None:
        raise HTTPException(status_code=404, detail="Plant not found")

    # Retrieve the reading
    record = db.get(ReadingRecord, (plant_id, reading_date))

    if record is None:
        raise HTTPException(status_code=404, detail="Reading not found")

    return record

@router.get("/{reading_type}/{reading_date}")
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
@router.patch("/{reading_date}", status_code=200)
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
@router.delete("/{reading_date}", status_code=204)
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