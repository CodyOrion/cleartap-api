from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError

from app.routers import users, organizations, plants, readings
from app.exceptions import validation_exception_handler

app = FastAPI(
    title="ClearTap API",
    description="Open-source water treatment management for small and rural communities.",
    version="0.1.0"
)

app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler
)

app.include_router(users.router)
app.include_router(organizations.router)
app.include_router(plants.router)
app.include_router(readings.router)

