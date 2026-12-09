import json
from fastapi import FastAPI
from pydantic import BaseModel , field_validator
from catboost import CatBoostRegressor
import pandas as pd
import os
from fastapi import Header, HTTPException, Depends

API_KEY = os.getenv("API_KEY")

def vrfy_api_key(x_api_key: str = Header(...)):
    if not API_KEY or x_api_key != API_KEY:
        raise HTTPException(status_code=403, detail="Неверный API-ключ")


app = FastAPI(title="Car Price Predictor API")

model = CatBoostRegressor()
model.load_model("Ml_car_price_catboost.cbm")

with open("categories.json", "r", encoding="utf-8") as f:
    CATEGORIES = json.load(f)

FUEL_MAP = {
    "дизель": "Diesel",
    "diesel": "Diesel",
    "бензин": "Essence",
    "petrol": "Essence",
    "essence": "Essence",
    "гибрид": "Hybride",
    "hybrid": "Hybride",
    "hybride": "Hybride",
    "электро": "Electrique",
    "electric": "Electrique",
    "electrique": "Electrique",
    "газ": "LPG",
    "гбо": "LPG",
    "lpg": "LPG",
    "неизвестно": "--",
    "--": "--",
}

TRANSMISSION_MAP = {
    "механика": "Manuelle",
    "мкпп": "Manuelle",
    "мануал": "Manuelle",
    "manual": "Manuelle",
    "manuelle": "Manuelle",
    "автомат": "Automatique",
    "акпп": "Automatique",
    "automatic": "Automatique",
    "automatique": "Automatique",
    "неизвестно": "--",
    "--": "--",
}

FIRST_HAND_MAP = {
    "да": "Oui",
    "yes": "Oui",
    "oui": "Oui",
    "нет": "Non",
    "no": "Non",
    "non": "Non",
    "неизвестно": "Unknown",
    "unknown": "Unknown",
}

ORIGIN_MAP = {
    "местная": "WW au Maroc",
    "куплена в салоне": "WW au Maroc",
    "бу": "WW au Maroc",
    "растаможена": "Dédouanée",
    "dédouanée": "Dédouanée",
    "пригнана новая": "Importée neuve",
    "importée neuve": "Importée neuve",
    "не растаможена": "Pas encore dédouanée",
    "pas encore dédouanée": "Pas encore dédouanée",
    "неизвестно": "Unknown",
    "unknown": "Unknown",
}

OPTION_MAP = {
    "да": 1,
    "есть": 1,
    "yes": 1,
    "true": 1,
    "1": 1,
    "нет": 0,
    "нету": 0,
    "no": 0,
    "false": 0,
    "0": 0,
}


def normalize(value: str, mapping: dict, default: str) -> str:
    return mapping.get(value.strip().lower(), default)


def normalize_option(value: str) -> int:
    return OPTION_MAP.get(value.strip().lower(), 0)


def volume_to_cv(engine_volume: float, fuel_type: str) -> float:
    if fuel_type == "Diesel":
        return float(max(4, round(engine_volume * 4.0)))
    return float(max(5, round(engine_volume * 5.7)))


class CarFeatures(BaseModel):
    brand: str
    model: str
    origin: str = "растаможена"
    first_hand: str = "нет"
    fuel_type: str = "бензин"
    transmission: str = "механика"
    mileage: float
    doors: float = 4
    year: float
    engine_volume: float
    air_conditioning: str = "нет"
    alloy_wheels: str = "нет"
    parking_sensors: str = "нет"
    cruise_control: str = "нет"
    sunroof: str = "нет"


@field_validator("engine_volume" , mode = "before")
@classmethod
def clean_engine_volume(cls , v):
    if isinstance(v , str):
        return v.replace("," , ".").replace(" " , "")
    return v
    
@field_validator("mileage" , mode = "before")
@classmethod
def clean_mileage(cls , v):
    if isinstance(v , str):
        return v.replace(" ", "").replace(",", "").replace(".", "")
    return v


@app.post("/predict" , dependencies = [Depends(vrfy_api_key)])
def predict_price(car: CarFeatures):
    fuel_clean = normalize(car.fuel_type, FUEL_MAP, "--")

    row = {
        "brand": normalize(car.brand, CATEGORIES["brand"], "Unknown"),
        "model": normalize(car.model, CATEGORIES["model"], car.model.strip()),
        "origin": normalize(car.origin, ORIGIN_MAP, "Unknown"),
        "first_hand": normalize(car.first_hand, FIRST_HAND_MAP, "Unknown"),
        "fuel_type": fuel_clean,
        "transmission": normalize(car.transmission, TRANSMISSION_MAP, "--"),
        "score": 0.0,
        "mileage_num": car.mileage,
        "doors_car": car.doors,
        "model_year_car": car.year,
        "fiscal_power_enc": volume_to_cv(car.engine_volume, fuel_clean),
        "Climatisation": normalize_option(car.air_conditioning),
        "Jantes aluminium": normalize_option(car.alloy_wheels),
        "Radar de recul": normalize_option(car.parking_sensors),
        "Régulateur de vitesse": normalize_option(car.cruise_control),
        "Toit ouvrant": normalize_option(car.sunroof),
        "Unknown": 0,
    }

    input_df = pd.DataFrame([row])
    prediction = model.predict(input_df)[0]
    return {"predicted_price": int(round(prediction))}