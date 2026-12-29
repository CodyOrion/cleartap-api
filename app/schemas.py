from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field
from uuid import UUID

## User Schemas

## Creation Schemas
class OrganizationCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1, max_length=100)

class PlantCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1, max_length=100)
    organization_id: UUID

class Reading(BaseModel):
    model_config = ConfigDict(extra="forbid")

    turbidity: Decimal | None = Field(default=None, ge=0, max_digits=4, decimal_places=2)
    chlorine_free: Decimal | None = Field(default=None, ge=0, max_digits=4, decimal_places=2)
    chlorine_total: Decimal | None = Field(default=None, ge=0, max_digits=4, decimal_places=2)
    iron: Decimal | None = Field(default=None, ge=0, max_digits=4, decimal_places=3)
    manganese: Decimal | None = Field(default=None, ge=0, max_digits=4, decimal_places=3)

## Response Schemas

class OrganizationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str

class PlantResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    organization_id: UUID