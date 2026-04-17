from fastapi import FastAPI
from schemas import Car
from model import predict_all, detect_collisions

app = FastAPI(title="Trajectory Prediction API")

@app.get("/")
def root():
    return {"message": "Trajectory Prediction API"}

@app.post("/predict/")
def predict(cars: list[Car], t: int = 3):
    predicted = predict_all(cars, t)
    warnings = detect_collisions(predicted)

    return {
        "future_positions": predicted,
        "warnings": warnings
    }
