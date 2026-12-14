from pathlib import Path
import joblib
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

MODEL_PATH = Path(__file__).resolve().parents[1] / "model" / "iris_classifier.joblib"
app = FastAPI(title="Dockerized AI Model API", description="A container-ready REST API serving an Iris classifier.", version="1.0.0")
_bundle = None

def get_model_bundle():
    global _bundle
    if _bundle is None:
        if not MODEL_PATH.exists():
            raise RuntimeError("Model file not found. Run python train_model.py before starting the API.")
        _bundle = joblib.load(MODEL_PATH)
    return _bundle

class IrisFeatures(BaseModel):
    sepal_length: float = Field(gt=0, le=10, examples=[5.1])
    sepal_width: float = Field(gt=0, le=10, examples=[3.5])
    petal_length: float = Field(gt=0, le=10, examples=[1.4])
    petal_width: float = Field(gt=0, le=10, examples=[0.2])

class Prediction(BaseModel):
    species: str
    class_id: int
    probabilities: dict[str, float]

@app.get("/")
def root():
    return {"message": "Dockerized AI Model API is running", "docs": "/docs", "health": "/health"}

@app.get("/health")
def health():
    try:
        get_model_bundle()
        return {"status": "healthy", "model_loaded": True}
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

@app.post("/predict", response_model=Prediction)
def predict(features: IrisFeatures):
    try:
        bundle = get_model_bundle()
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    values = [[features.sepal_length, features.sepal_width, features.petal_length, features.petal_width]]
    model = bundle["model"]
    class_id = int(model.predict(values)[0])
    probabilities = model.predict_proba(values)[0]
    names = bundle["target_names"]
    return Prediction(
        species=str(names[class_id]),
        class_id=class_id,
        probabilities={str(names[i]): round(float(p), 4) for i, p in enumerate(probabilities)},
    )
