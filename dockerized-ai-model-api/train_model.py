from pathlib import Path
import joblib
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parent
MODEL_DIR = ROOT / "model"
MODEL_PATH = MODEL_DIR / "iris_classifier.joblib"

def train_and_save():
    iris = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(
        iris.data, iris.target, test_size=0.2, random_state=42, stratify=iris.target
    )
    model = make_pipeline(StandardScaler(), RandomForestClassifier(n_estimators=150, random_state=42))
    model.fit(X_train, y_train)
    accuracy = model.score(X_test, y_test)
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump({"model": model, "target_names": iris.target_names.tolist()}, MODEL_PATH)
    print(f"Saved model to {MODEL_PATH}; hold-out accuracy: {accuracy:.3f}")
    return MODEL_PATH

if __name__ == "__main__":
    train_and_save()
