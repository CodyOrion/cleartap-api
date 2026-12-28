from datetime import date
from fastapi import FastAPI, HTTPException, Depends, Response
from sqlalchemy.orm import Session
from uuid import UUID

from app.database import get_db
from app.models import Plant, ReadingRecord
from app.routers import organizations, plants, readings
from app.schemas import (
    Reading
)

app = FastAPI(
    title="ClearTap API",
    description="Open-source water treatment management for small and rural communities.",
    version="0.1.0"
)
app.include_router(organizations.router)
app.include_router(plants.router)
app.include_router(plants.router)