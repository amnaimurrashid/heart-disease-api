# Heart Disease Prediction API

A FastAPI-based REST API for predicting heart disease risk, built with Pydantic, Scikit-Learn, Joblib, Docker, and deployed on Render.

- **Live Swagger UI:** https://heart-disease-api-e18l.onrender.com/docs
- **Model Type:** `RandomForestClassifier` (loaded during startup via FastAPI `lifespan`)
- **Input Features:** `age`, `sex`, `cp`, `trestbps`, `chol`, `fbs`, `restecg`, `thalach`, `exang`, `oldpeak`, `slope`, `ca`, `thal`

## Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/health` | Service health check |
| `GET` | `/info` | Loaded model metadata and feature list |
| `POST` | `/predict` | Heart disease prediction and probability score |

## Quick Test (`curl`)

```bash
curl -X GET "[https://heart-disease-api-e18l.onrender.com/health](https://heart-disease-api-e18l.onrender.com/health)"

curl -X GET "[https://heart-disease-api-e18l.onrender.com/info](https://heart-disease-api-e18l.onrender.com/info)"

curl -X POST "[https://heart-disease-api-e18l.onrender.com/predict](https://heart-disease-api-e18l.onrender.com/predict)" \
  -H "Content-Type: application/json" \
  -d '{
    "age": 58,
    "sex": 1,
    "cp": 2,
    "trestbps": 130,
    "chol": 240,
    "fbs": 0,
    "restecg": 1,
    "thalach": 150,
    "exang": 0,
    "oldpeak": 1.2,
    "slope": 1,
    "ca": 0,
    "thal": 2
  }'
```

## Run Locally with Docker

```bash
git clone [https://github.com/amnaimurrashid/heart-disease-api.git](https://github.com/amnaimurrashid/heart-disease-api.git)
cd heart-disease-api
docker-compose up --build
```

Once running, open Swagger UI at `http://localhost:8000/docs`.

## Deployment Notes

- On Render's free tier, idle instances may spin down and take around 50 seconds to respond on the first request.
- If the live link is temporarily sleeping when checked, you can verify the full API locally using the Docker command above.
