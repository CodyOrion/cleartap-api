from fastapi import FastAPI

app = FastAPI()

@app.get("/readings")
def get_reading():
    return {"message": "All readings for the day"}

@app.get("/readings/chlorine_free")
def get_chlorine_reading():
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