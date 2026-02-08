## Component Data Validation
import os
import pandas as pd
from src.datascience import logger
from src.datascience.entity.config_entity import (DataValidationconfig)

class DataValidation:
    def __init__(self, config:DataValidationconfig):
        self.config=config

    def validate_all_colums(self):
        try:
            Validation_status=None
            data=pd.read_csv(self.config.unzip_data_dir)
            all_cols=list(data.columns)

            all_schema=self.config.all_schema.keys()
            # schema_target_col_name=self.config.all_schema.TARGET_COLUMNS.name
            # print(schema_target_col_name)

            for col in all_cols:
                if col not in all_schema:
                    Validation_status=False
                    # Edit the status file
                    with open(self.config.STATUS_FILE, "w") as f:
                        f.write(f"Validation status:{Validation_status}")
                else:
                    Validation_status=True
                    with open(self.config.STATUS_FILE, "w") as f:
                        f.write(f"Validation status:{Validation_status}")

            logger.info(f"Data Validation Done Succesfully")
            return Validation_status
        except Exception as e:
            raise e

                

