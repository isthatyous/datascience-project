# component
from sklearn.model_selection import train_test_split
import pandas as pd
import os
from pathlib import Path
from src.datascience import logger
from src.datascience.entity.config_entity import *

class DataTransformation:
    def __init__(self,config: DataTransformationConfig):
        self.config=config

    def train_test_split_dataset(self):
        try:
            data=pd.read_csv(self.config.data_path)

            train, test = train_test_split(data)

            train.to_csv(os.path.join(self.config.root_dir, "train.csv"),index=False)
            test.to_csv(os.path.join(self.config.root_dir, "test.csv"),index=False)
            logger.info("splitted data in to training and test sets")
            logger.info(train.shape)
            logger.info(test.shape)
           

        except Exception as e:
            raise e

        

