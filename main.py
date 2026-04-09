from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to Nelle's API 🚀"}

roads = [
    {"city": "Gatineau", "traffic": "low"},
    {"city": "Ottawa", "traffic": "high"},
]

@app.get("/roads")
def get_roads():
    return roads

@app.post("/roads")
def add_road(city: str, traffic: str):
    new_road = {"city": city, "traffic": traffic}
    roads.append(new_road)
    return {"message": "Road added successfully", "data": new_road}
