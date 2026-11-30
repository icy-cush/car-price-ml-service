from fastapi import FastAPI
from pydantic import BaseModel
from catboost import CatBoostRegressor
import pandas as pd

app = FastAPI(title = "Car Price Predictor API")
model = CatBoostRegressor()
model.load_model("Ml_car_price_catboost.cbm")

class CarFeatures(BaseModel):
    brand: str
    model: str
    origin: str
    first_hand: str
    fuel_type: str
    transmission: str
    score: float
    mileage_num: float
    doors_car: float
    model_year_car: float
    fiscal_power_enc: float
    climatisation: int = 0
    jantes_aluminium: int = 0
    radar_de_recul: int = 0
    regulateur_de_vitesse: int = 0
    toit_ouvrant: int = 0
    unknown: int = 0

@app.post("/predict")
def predict_price(car: CarFeatures):
    row = {
        "brand": car.brand,
        "model": car.model,
        "origin": car.origin,
        "first_hand": car.first_hand,
        "fuel_type": car.fuel_type,
        "transmission": car.transmission,
        "score": car.score,
        "mileage_num": car.mileage_num,
        "doors_car": car.doors_car,
        "model_year_car": car.model_year_car,
        "fiscal_power_enc": car.fiscal_power_enc,
        "Climatisation": car.climatisation,
        "Jantes aluminium": car.jantes_aluminium,
        "Radar de recul": car.radar_de_recul,
        "Régulateur de vitesse": car.regulateur_de_vitesse,
        "Toit ouvrant": car.toit_ouvrant,
        "Unknown": car.unknown,
    }
    input_df = pd.DataFrame([row])
    prediction = model.predict(input_df)[0]
    return {"predicted_price": round(float(prediction), 2)}