"""Request/response shapes. Pydantic validates every request before it reaches the model."""

from typing import Literal, Optional

from pydantic import BaseModel, Field, model_validator

OceanProximity = Literal["<1H OCEAN", "INLAND", "ISLAND", "NEAR BAY", "NEAR OCEAN"]


class NeighbourhoodInput(BaseModel):
    """One California neighbourhood (census block group), same columns the model was trained on.

    Ranges follow the training data (Phase 2), slightly widened. Values far outside them would
    force the model to extrapolate (Lesson 5.4), so we reject them instead.
    """

    longitude: float = Field(ge=-125, le=-114, description="Degrees west, e.g. -118.3")
    latitude: float = Field(ge=32, le=42.5, description="Degrees north, e.g. 34.1")
    housing_median_age: float = Field(ge=1, le=60, description="Median age of houses, years")
    total_rooms: float = Field(gt=0, le=40_000)
    total_bedrooms: Optional[float] = Field(default=None, gt=0, le=7_000, description="May be left empty")
    population: float = Field(gt=0, le=36_000)
    households: float = Field(gt=0, le=6_500)
    median_income: float = Field(ge=0.5, le=15, description="In $10,000 units: 6.0 = $60,000")
    ocean_proximity: OceanProximity

    @model_validator(mode="after")
    def check_consistency(self):
        if self.total_bedrooms is not None and self.total_bedrooms > self.total_rooms:
            raise ValueError("total_bedrooms cannot be larger than total_rooms")
        if self.households > self.population:
            raise ValueError("households cannot be larger than population")
        return self

    model_config = {
        "json_schema_extra": {
            "example": {
                "longitude": -118.3, "latitude": 34.1, "housing_median_age": 30,
                "total_rooms": 2500, "total_bedrooms": 500, "population": 1200,
                "households": 450, "median_income": 6.0, "ocean_proximity": "<1H OCEAN",
            }
        }
    }


class PredictionOutput(BaseModel):
    predicted_price: float = Field(description="Predicted median house value in US dollars")
    typical_error: float = Field(description="Test-set RMSE: how far off a prediction typically is")
    warning: Optional[str] = None
