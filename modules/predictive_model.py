
import joblib
import pandas as pd

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline

from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)

from data.generate_dataset import generate_dataset


MODEL_DIR = Path("models")
MODEL_PATH = MODEL_DIR / "predictive_models.joblib"


CATEGORICAL_FEATURES = [
    "bank_verification",
    "document_status",
    "application_stage"
]


def build_preprocessor():

    return ColumnTransformer(
        transformers=[
            (
                "categorical",
                OneHotEncoder(handle_unknown="ignore"),
                CATEGORICAL_FEATURES
            )
        ],
        remainder="passthrough"
    )


def train_models():

    # Generate training data
    data = generate_dataset()

    X = data.drop(columns=["delay"])
    y = data["delay"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    preprocessor = build_preprocessor()

    # Decision Tree
    decision_tree = Pipeline([
        ("preprocessor", preprocessor),
        ("classifier", DecisionTreeClassifier(
            max_depth=4,
            random_state=42,
            class_weight="balanced"
        ))
    ])

    # Random Forest
    random_forest = Pipeline([
        ("preprocessor", build_preprocessor()),
        ("classifier", RandomForestClassifier(
            n_estimators=100,
            max_depth=5,
            random_state=42,
            class_weight="balanced",
            n_jobs=-1
        ))
    ])

    decision_tree.fit(X_train, y_train)
    random_forest.fit(X_train, y_train)

    return {
        "decision_tree": decision_tree,
        "random_forest": random_forest,
        "X_test": X_test,
        "y_test": y_test
    }


def evaluate_model(model, X_test, y_test):

    predictions = model.predict(X_test)

    return {
        "accuracy": round(accuracy_score(y_test, predictions) * 100, 2),
        "precision": round(
            precision_score(y_test, predictions, zero_division=0), 3
        ),
        "recall": round(
            recall_score(y_test, predictions, zero_division=0), 3
        ),
        "f1_score": round(
            f1_score(y_test, predictions, zero_division=0), 3
        ),
        "confusion_matrix": confusion_matrix(
            y_test, predictions
        ).tolist()
    }


def predict_delay(model, application):

    application_df = pd.DataFrame([application])

    prediction = int(model.predict(application_df)[0])

    probability = model.predict_proba(application_df)[0][1]

    return {
        "predicted_delay": bool(prediction),
        "risk_score": round(float(probability) * 100, 2)
    }


def save_models(models):

    MODEL_DIR.mkdir(exist_ok=True)

    joblib.dump(models, MODEL_PATH)

    print("Models saved successfully.")


def load_models():

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Models not found. Train the models first."
        )

    return joblib.load(MODEL_PATH)


if __name__ == "__main__":

    trained_models = train_models()

    decision_tree = trained_models["decision_tree"]
    random_forest = trained_models["random_forest"]

    X_test = trained_models["X_test"]
    y_test = trained_models["y_test"]

    print("\nDECISION TREE")
    print(evaluate_model(decision_tree, X_test, y_test))

    print("\nRANDOM FOREST")
    print(evaluate_model(random_forest, X_test, y_test))

    # Save only trained models, not the test dataset
    save_models({
        "decision_tree": decision_tree,
        "random_forest": random_forest
    })
