import os
import logging
from pathlib import Path
# import pandas as pd
from dotenv import load_dotenv

load_dotenv()
from kaggle.api.kaggle_api_extended import KaggleApi
token =os.getenv("KAGGLE_API_TOKEN")
if token is None:
    raise ValueError ("no token exist")

def get_data(my_path):
    output_path = Path(my_path)

    # Create destination directory if it doesn't exist
    output_path.mkdir(parents=True, exist_ok=True)
    print(output_path)

    # Download dataset from Kaggle
    api = KaggleApi()
    api.authenticate()

    api.dataset_download_files(
        dataset="martj42/international-football-results-from-1872-to-2017",
        path=str(output_path),
        unzip=True
    )

    logging.info("Dataset downloaded successfully.")


    
get_data("new_data/")