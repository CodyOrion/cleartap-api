from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Organization
from app.schemas import OrganizationCreate, OrganizationResponse

router = APIRouter(
    prefix="/organizations",
    tags=["Organizations"]
)

## Organization functions
# Create a new organization
@router.post("", status_code=201, response_model=OrganizationResponse)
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
@router.get("/{organization_id}", response_model=OrganizationResponse)
def get_organization(
    organization_id: UUID,
    db: Session = Depends(get_db)
):
    organization = db.get(Organization, organization_id)

    if organization is None:
        raise HTTPException(status_code=404, detail="Organization not found")

    return organization