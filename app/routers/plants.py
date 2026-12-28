from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Organization, Plant
from app.schemas import PlantCreate, PlantResponse

router = APIRouter(
    prefix="/plants",
    tags=["Plants"]
)

## Plant functions
# Create a new plant
@router.post("", status_code=201, response_model=PlantResponse)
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

@router.get("/{plant_id}", response_model=PlantResponse)
def get_plant(
    plant_id: UUID, 
    db: Session = Depends(get_db)
):
    plant = db.get(Plant, plant_id)

    if plant is None:
        raise HTTPException(status_code=404, detail="Plant not found")

    return plant