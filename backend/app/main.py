"""FastAPI app: our own trained model behind an HTTP endpoint (no LLM involved)."""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .predictor import HousePricePredictor
from .schemas import NeighbourhoodInput, PredictionOutput

predictor: HousePricePredictor | None = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global predictor
    predictor = HousePricePredictor()   # load the model ONCE at start-up, not per request
    yield


app = FastAPI(
    title="California House Price Predictor",
    description="Predicts a neighbourhood's median house value with the model trained in Phases 4-7.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],   # Angular dev server (Lesson 8.3)
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": predictor is not None}


@app.get("/model-info")
def model_info():
    return predictor.info


@app.post("/predict", response_model=PredictionOutput)
def predict(neighbourhood: NeighbourhoodInput):
    return predictor.predict(neighbourhood.model_dump())
