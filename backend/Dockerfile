# Backend image: FastAPI + our saved model.
# Build context is the PROJECT ROOT (see docker-compose.yml), because the API needs
# backend/ (the app), src/ (add_ratio_features, used inside the saved pipeline) and models/.
FROM python:3.14-slim

WORKDIR /app

# Install dependencies first: this layer is cached until requirements change.
COPY backend/requirements.txt backend/requirements.txt
RUN pip install --no-cache-dir -r backend/requirements.txt

COPY src/ src/
COPY models/ models/
COPY backend/ backend/

# Don't run as root inside the container.
RUN useradd --create-home appuser
USER appuser

EXPOSE 8000
CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
