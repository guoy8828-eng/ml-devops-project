

class MLModel:
    def __init__(self):
        self.model = None

    def load_model(self, path: str):
        import joblib

        self.model = joblib.load(path)

    def predict(self, features):
        return self.model.predict(features)

    def predict_proba(self, features):
        return self.model.predict_proba(features)
