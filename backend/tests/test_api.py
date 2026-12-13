"""API tests. Run from the project root:  .venv/bin/pytest backend/tests -v"""

import pytest
from fastapi.testclient import TestClient

from backend.app.main import app

VALID = {
    "longitude": -118.3, "latitude": 34.1, "housing_median_age": 30,
    "total_rooms": 2500, "total_bedrooms": 500, "population": 1200,
    "households": 450, "median_income": 6.0, "ocean_proximity": "<1H OCEAN",
}


@pytest.fixture(scope="module")
def client():
    with TestClient(app) as c:   # `with` runs start-up, so the model gets loaded
        yield c


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "model_loaded": True}


def test_model_info_lists_inputs(client):
    info = client.get("/model-info").json()
    assert "median_income" in info["input_columns"]
    assert info["test_rmse"] > 0


def test_predict_returns_a_sensible_price(client):
    response = client.post("/predict", json=VALID)
    assert response.status_code == 200
    body = response.json()
    assert 100_000 < body["predicted_price"] < 500_000
    assert body["typical_error"] > 0


def test_missing_bedrooms_is_allowed(client):
    data = {**VALID, "total_bedrooms": None}
    assert client.post("/predict", json=data).status_code == 200


def test_richer_neighbourhood_predicts_higher_price(client):
    poorer = client.post("/predict", json={**VALID, "median_income": 3.0}).json()["predicted_price"]
    richer = client.post("/predict", json={**VALID, "median_income": 9.0}).json()["predicted_price"]
    assert richer > poorer   # the model learned income → price (Phase 4)


def test_inland_cheaper_than_coast(client):
    coast = client.post("/predict", json=VALID).json()["predicted_price"]
    inland = client.post("/predict", json={**VALID, "ocean_proximity": "INLAND"}).json()["predicted_price"]
    assert inland < coast   # one-hot ocean_proximity (Lesson 7.1)


@pytest.mark.parametrize("field, bad_value", [
    ("median_income", -1),            # below range
    ("median_income", 50),            # above range
    ("latitude", 51.5),               # outside California
    ("total_rooms", 0),               # must be > 0
    ("ocean_proximity", "BEACH"),     # unknown category
    ("population", "many"),           # not a number
])
def test_invalid_values_are_rejected(client, field, bad_value):
    response = client.post("/predict", json={**VALID, field: bad_value})
    assert response.status_code == 422   # FastAPI's "validation error"


def test_missing_required_field_is_rejected(client):
    data = {k: v for k, v in VALID.items() if k != "median_income"}
    assert client.post("/predict", json=data).status_code == 422


def test_bedrooms_more_than_rooms_is_rejected(client):
    response = client.post("/predict", json={**VALID, "total_bedrooms": 3000})
    assert response.status_code == 422
    assert "total_bedrooms cannot be larger" in response.text


def test_normal_prediction_has_no_warning(client):
    assert client.post("/predict", json=VALID).json()["warning"] is None


def test_price_rises_with_income_in_the_reliable_range(client):
    prices = [client.post("/predict", json={**VALID, "median_income": income}).json()["predicted_price"]
              for income in [2, 4, 6, 8, 10]]
    assert prices == sorted(prices)


def test_very_high_income_carries_warning(client):
    # Known limitation: above income ~12 the degree-2 curve bends down (few, capped training rows).
    body = client.post("/predict", json={**VALID, "median_income": 15.0}).json()
    assert "500" in body["warning"]
