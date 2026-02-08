import os
from src.datascience import logger
import yaml
import joblib
import json
from pathlib import Path
from box import ConfigBox
from box.exceptions import BoxValueError
from ensure import ensure_annotations

@ensure_annotations
def read_yaml(path_to_yaml : Path) -> ConfigBox:
    try:
        with open(path_to_yaml) as yaml_file:
            content=yaml.safe_load(yaml_file)
            logger.info(f"Yaml file: {path_to_yaml} loaded succesfully")
            return ConfigBox(content)
    except BoxValueError:
        raise ValueError("yaml file empty")
    except Exception as e:
        raise e

@ensure_annotations
def create_directories(path_to_directories: list, verbose=True):
    """create list of directories
    
    Args:
        path_to_directories (list): list of path of directories
        ignore_log (bool,optional): ignore if multiple dirs is to be created.
        
    """
    for path in path_to_directories:
        os.makedirs(path,exist_ok=True)
        if verbose:
            logger.info(f"Created directory at: {path}")

@ensure_annotations
def save_json(path: Path, data: dict):
    """save json data

    Args:
        path (Path): path to json file
        data (dict): data to be saved in json file
    """
    with open(path,'w') as f:
        json.dump(data, f, indent=4)
        logger.info(f"Json file saved at: {path}")


@ensure_annotations
def load_json(path: Path) -> ConfigBox:
   
    with open(path) as json_file:
        content=json.load(json_file)
        logger.info(f"Json file loadded succesfully from: {path}")
        return ConfigBox(content)
    

@ensure_annotations
def save_bin(path: Path, data: any):
    """save binary files

    Args:
        path (Path): path to binary file
        data (any): data to be saved in binary file
    """
    joblib.dump(value=data,filename=path)
    logger.info(f"Binary file saved succesfully at: {path}")


@ensure_annotations
def load_bin(path: Path) -> any:

    data=joblib.load(path)
    logger.info(f"Binary file loaded succesfully from: {path}")
    return data
       
       