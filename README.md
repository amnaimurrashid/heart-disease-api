## Heart Disease Prediction API

FastAPI, Pydantic, Scikit-Learn, Joblib, Docker, এবং Render দিয়ে ডিপ্লয় করা Heart Disease Prediction REST API।

- **Swagger UI / Docs:** https://heart-disease-api-e18l.onrender.com/docs
- **Model Type:** `RandomForestClassifier` (loaded via FastAPI `lifespan`)
- **Features:** `age`, `sex`, `cp`, `trestbps`, `chol`, `fbs`, `restecg`, `thalach`, `exang`, `oldpeak`, `slope`, `ca`, `thal`

### Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/health` | সার্ভিস হেলথ চেক |
| `GET` | `/info` | লোড হওয়া মডেল টাইপ ও ফিচার তালিকা |
| `POST` | `/predict` | হার্ট ডিজিজ প্রেডিকশন ও প্রোবাবিলিটি |

### Quick Test (`curl`)

curl -X GET "https://heart-disease-api-e18l.onrender.com/health"

curl -X GET "https://heart-disease-api-e18l.onrender.com/info"

curl -X POST "https://heart-disease-api-e18l.onrender.com/predict" \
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

### Deployment Notes

- Render Free tier-এ কিছুক্ষণ ইনঅ্যাক্টিভ থাকলে প্রথম রিকোয়েস্টে cold start-এর কারণে ~50 সেকেন্ড সময় লাগতে পারে।
- `scikit-learn` ভার্সন ওয়ার্নিং এড়াতে চাইলে ট্রেনিংয়ের সাথে মিলিয়ে ভার্সন পিন করে রাখুন (যেমন `scikit-learn==1.6.1`)।
