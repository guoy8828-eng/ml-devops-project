import mlflow
import mlflow.sklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score
import joblib
import os


def load_data():
    """Load and prepare dataset"""
    # This would be replaced with your actual data loading logic
    from sklearn.datasets import make_classification

    X, y = make_classification(
        n_samples=1000, n_features=3, n_redundant=0, n_informative=3, random_state=42
    )
    return X, y


def train_model():
    """Train model with MLflow tracking"""

    # Set MLflow tracking
    mlflow.set_tracking_uri("file:///app/ml/mlruns")
    mlflow.set_experiment("ml_devops_project")

    # Load data
    X, y = load_data()
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Experiment 1: Baseline model
    with mlflow.start_run(run_name="baseline_model"):
        # Log parameters
        mlflow.log_param("model_type", "RandomForest")
        mlflow.log_param("n_estimators", 100)
        mlflow.log_param("max_depth", 10)
        mlflow.log_param("dataset_version", "v1")
        mlflow.log_param("git_commit", os.getenv("GIT_COMMIT", "local"))

        # Train model
        model = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)
        model.fit(X_train, y_train)

        # Evaluate
        y_pred = model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred, average="weighted")

        # Log metrics
        mlflow.log_metric("accuracy", accuracy)
        mlflow.log_metric("f1_score", f1)

        # Log model
        mlflow.sklearn.log_model(model, "model")

        # Save model locally
        os.makedirs("ml/registry", exist_ok=True)
        joblib.dump(model, "ml/registry/model_baseline.pkl")

    # Experiment 2: Improved model
    with mlflow.start_run(run_name="improved_model"):
        # Log parameters
        mlflow.log_param("model_type", "RandomForest")
        mlflow.log_param("n_estimators", 200)
        mlflow.log_param("max_depth", 15)
        mlflow.log_param("dataset_version", "v2")
        mlflow.log_param("git_commit", os.getenv("GIT_COMMIT", "local"))

        # Train improved model
        model_improved = RandomForestClassifier(
            n_estimators=200, max_depth=15, random_state=42
        )
        model_improved.fit(X_train, y_train)

        # Evaluate
        y_pred_improved = model_improved.predict(X_test)
        accuracy_improved = accuracy_score(y_test, y_pred_improved)
        f1_improved = f1_score(y_test, y_pred_improved, average="weighted")

        # Log metrics
        mlflow.log_metric("accuracy", accuracy_improved)
        mlflow.log_metric("f1_score", f1_improved)

        # Log model
        mlflow.sklearn.log_model(model_improved, "model")

        # Save improved model as production model
        joblib.dump(model_improved, "ml/registry/model.pkl")


if __name__ == "__main__":
    train_model()
