from src.datascience.config.configuration import ConfigurationManager
from src.datascience.components.data_transformation import DataTransformation
from src.datascience import logger
from pathlib import Path



class DataTrainingPipeline:
    def __init__(self):
        pass


    def initiate_data_transformation(self):
        try: 
            with open(Path("artifacts/data_validation/status.txt"),'r') as f:
                status=f.read().split(":")[-1]
                print(f"Printing status here :{status}")
                if status=="True":
                    config=ConfigurationManager()
                    data_tranformation_config=config.data_transformation()
                    data_tranformation=DataTransformation(config=data_tranformation_config)
                    data_tranformation.train_test_split_dataset()
                else:
                    raise Exception("Your data set is not valid")
                
        except Exception as e:
            raise e