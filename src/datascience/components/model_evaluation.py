## Component
import pandas as pd
import os
from pathlib import Path
import joblib
import mlflow
import mlflow.sklearn
import numpy as np
from urllib.parse import urlparse 
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from src.datascience import logger
from src.datascience.utils.common import save_json
from src.datascience.entity.config_entity import (ModelEvaluationconfig)
from src.datascience import logger

os.environ["MLFLOW_TRACKING_URI"]="https://dagshub.com/shivamsingh22188/datascience-project.mlflow"
os.environ["MLFLOW_TRACKING_USERNAME"]="shivamsingh22188"
os.environ["MLFLOW_TRACKING_PASSWORD"]="60fc11fa119540ee1eaa125cbdbcd8f10e1fdf1a"


class ModelEvaluation:
    def __init__(self, config: ModelEvaluationconfig):
        self.config=config

    def eval_metrics(self,actual,predict):
        rmse=np.sqrt(mean_squared_error(actual,predict))
        mae=mean_absolute_error(actual,predict)
        r2=r2_score(actual,predict)
        logger.info("Model evaluation completed succesfully")
        return rmse, mae, r2
        

    def log_into_mlflow(self):
        model_from_joblib=joblib.load(self.config.model_path)

        ## Load the test dataset
        test_df=pd.read_csv(self.config.test_data_path)

        ## Split data set
        X_test = test_df.drop([self.config.target_column], axis=1)
        y_test=test_df[self.config.target_column]


        mlflow.set_tracking_uri(self.config.mlflow_uri)
        tracking_url_type_store=urlparse(mlflow.get_tracking_uri()).scheme
        mlflow.set_experiment("Wine Quality Prediction")
        logger.info("MlFlow started .....")


        with mlflow.start_run():
            predict_qualities=model_from_joblib.predict(X_test)
            rmse, mae, r2 =self.eval_metrics(y_test, predict_qualities)

            scores={"rmse": rmse, "mae":mae, "r2": r2}

            ## save metrics data to local files
            save_json(path=Path(self.config.metric_file_name), data=scores)

            # Logging metrics and params
            mlflow.log_params(dict(self.config.all_params))

            mlflow.log_metrics(scores)

            # Register Model (model registry doesnot work with file store)
            if tracking_url_type_store != "file":
                # register the model
                mlflow.sklearn.log_model(model_from_joblib, "model", registered_model_name="ElasticNetModel")
            else:
                mlflow.sklearn.log_model(model_from_joblib,"model")



    

        