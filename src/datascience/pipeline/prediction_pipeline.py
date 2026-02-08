import joblib
from pathlib import Path

class PredictionPipeline:
    def __init__(self):
        # Load model
        self.model=joblib.load(Path('artifacts/model_trainer/model.joblib'))

    def prediction(self,data):
        prediction=self.model.predict(data)
        return prediction