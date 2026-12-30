from fastapi import FastAPI

from app.routers import users, organizations, plants, readings

app = FastAPI(
    title="ClearTap API",
    description="Open-source water treatment management for small and rural communities.",
    version="0.1.0"
)
app.include_router(users.router)
app.include_router(organizations.router)
app.include_router(plants.router)
app.include_router(readings.router)

