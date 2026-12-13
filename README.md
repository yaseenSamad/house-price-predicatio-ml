# House Price Prediction — Machine Learning From Scratch

A learning project: predict house prices with **Linear Regression**, first implemented
from scratch with NumPy, then rebuilt with Scikit-learn, and finally served through a
FastAPI + Angular application.

The prediction is made by a model we train ourselves — no LLM API involved.

## Goals

1. Understand the ML concepts behind regression deeply.
2. Implement Linear Regression from scratch (Python + NumPy, no Scikit-learn).
3. Rebuild it with Scikit-learn and compare the two.
4. Ship it as a full-stack application (FastAPI, Angular, Docker).

## Dataset

**California Housing (1990 U.S. Census)** — 20,640 rows, 10 columns.
Each row describes one *census block group* (a small neighbourhood), not a single house.
The target we predict is `median_house_value`.

Source: <https://github.com/ageron/handson-ml2/tree/master/datasets/housing>
(originally from Pace & Barry, 1997, StatLib repository).

The raw CSV is **not committed** to Git. Download it into `data/raw/` (see setup below).

## Project structure

```
house-price-prediction/
├── data/
│   └── raw/            # original, untouched dataset (git-ignored)
├── notebooks/          # Jupyter notebooks, one per phase
├── src/                # reusable Python code: from-scratch model, split, metrics, features
├── experiments/        # experiment log (Phase 7)
├── models/             # saved final model + model_info.json (Phase 7)
├── backend/            # FastAPI app serving the model + pytest tests (Phase 8)
├── frontend/           # Angular form that calls the API (Phase 8)
├── docker-compose.yml  # runs backend + frontend together (Phase 8)
├── requirements.txt
├── PROJECT_PROGRESS.md # learning log: phases, concepts, pending work
└── README.md
```


## Setup

```bash
cd house-price-prediction
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
curl -L -o data/raw/housing.csv https://raw.githubusercontent.com/ageron/handson-ml2/master/datasets/housing/housing.csv
jupyter lab
```

## Run the API (Phase 8)

From the project root, with the virtual environment:

```bash
.venv/bin/uvicorn backend.app.main:app --reload --port 8000
```

Open http://localhost:8000/docs to try `/predict` in the browser. Run the tests with:

```bash
.venv/bin/pytest backend/tests -v
```

## Run the frontend (Phase 8)

With the API running on port 8000, in a second terminal:

```bash
cd frontend && npm install && npx ng serve
```

Open http://localhost:4200. Requests to `/api/*` are proxied to the API (`frontend/proxy.conf.json`).
Frontend tests: `cd frontend && npx ng test --watch=false`.

## Run everything with Docker (Phase 8)

```bash
docker compose up --build
```

Open http://localhost:8080 (app) or http://localhost:8000/docs (API). Stop with `docker compose down`.

## Progress

| Phase | Topic | Status |
|-------|-------|--------|
| 1 | Problem understanding & dataset exploration | ✅ Done |
| 2 | Exploratory data analysis | ✅ Done |
| 3 | Linear regression mathematics | ✅ Done |
| 4 | Linear regression from scratch | ✅ Done |
| 5 | Training & evaluation | ✅ Done |
| 6 | Scikit-learn implementation & comparison | ✅ Done |
| 7 | Model improvement | ✅ Done |
| 8 | Full-stack application | ✅ Complete |

Detailed notes: [PROJECT_PROGRESS.md](PROJECT_PROGRESS.md)
