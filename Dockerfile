FROM node:20-slim AS frontend-build
WORKDIR /app/aiforensicbuddy/frontend
COPY aiforensicbuddy/frontend/package.json ./
RUN npm install
COPY aiforensicbuddy/frontend/ ./
RUN npm run build

FROM python:3.12-slim
WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

COPY aiforensicbuddy/requirements.txt ./aiforensicbuddy/
RUN pip install --no-cache-dir -r aiforensicbuddy/requirements.txt

COPY main.py processing.py train.py models.py features.py rf_cctv_model.pkl ./
COPY aiforensicbuddy/backend/ ./aiforensicbuddy/backend/
COPY --from=frontend-build /app/aiforensicbuddy/frontend/dist ./aiforensicbuddy/frontend/dist

ENV PORT=8000
EXPOSE 8000

CMD uvicorn aiforensicbuddy.backend.api:app --host 0.0.0.0 --port ${PORT}
