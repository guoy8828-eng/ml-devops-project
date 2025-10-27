from pydantic import BaseModel
from typing import Optional


class PredictionRequest(BaseModel):
    feature1: float
    feature2: float
    feature3: float


class PredictionResponse(BaseModel):
    prediction: Optional[float] = None
    probability: Optional[float] = None
    error: Optional[str] = None
