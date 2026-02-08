#Component  Data Ingestion 
import urllib.request as request
from src.datascience import logger
from  zipfile import ZipFile
import os
from src.datascience.entity.config_entity import (DataIngestionconfig)

class DataIngestion:
    def __init__(self,config: DataIngestionconfig):
        self.config=config

    def download_file(self):
        # check if the data exists or not
        if not os.path.exists(self.config.local_data_file):
            filename,headers=request.urlretrieve(
                url=self.config.source_URL,
                filename=self.config.local_data_file
            )
            logger.info(f"{filename} download with following info: \n{headers}")
            logger.info(f"Data downloaded successfully")
        else:
            logger.info(f"file already exists")

   
    def extract_zip_file(self):
        unzip_path=self.config.unzip_dir
        with ZipFile(self.config.local_data_file,"r") as zip_ref:
            zip_ref.extractall(unzip_path)
            logger.info("file unziped succesfully")


