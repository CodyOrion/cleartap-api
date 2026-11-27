from fastapi import FastAPI
from datetime import datetime

app = FastAPI()

# All get functions
@app.get("/readings")
def get_reading():
    return {"message": "All readings for the day"}
@app.post("/readings/chlorine_free")
def post_chlorine_free_reading():
    return {"message": "Chlorine free reading for the day"}

@app.get("/readings/chlorine_total")
def get_chlorine_total_reading():
    return {"message": "Chlorine total reading for the day"}

@app.get("/readings/iron")
def get_iron_reading():
    return {"message": "Iron reading for the day"}

@app.get("/readings/manganese")
def get_manganese_reading():
    return {"message": "Manganese reading for the day"}


# All post functions
@app.post("/readings")
def create_reading():
    return {"message": "Post readings for the day"}

@app.post("/readings/chlorine_free")
def post_chlorine_free_reading():
    return {"message": "Post hlorine free reading for the day"}

@app.post("/readings/chlorine_total")
def post_chlorine_total_reading():
    return {"message": "Chlorine total reading for the day"}

@app.post("/readings/iron")
def post_iron_reading():
    return {"message": "Post iron reading for the day"}

@app.post("/readings/manganese")
def post_manganese_reading():
    return {"message": "Post manganese reading for the day"}