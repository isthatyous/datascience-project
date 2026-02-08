import os
import sys
import logging

logging_format='[%(asctime)s: %(module)s: %(levelname)s: %(message)s]'

log_dir="logs"
log_filepath=os.path.join(log_dir,'logging.log')
os.makedirs(log_dir,exist_ok=True)

logging.basicConfig(
    format=logging_format,
    level=logging.INFO,
    handlers=[
        logging.FileHandler(log_filepath),
        logging.StreamHandler(sys.stdout)
    ]

)

logger=logging.getLogger("datasciencelogger")

