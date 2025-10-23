import os
import pandas as pd
from google.cloud import storage

def upload_to_gcs(bucket_name, object_name, local_file):
    client = storage.Client()
    bucket = client.bucket(bucket_name)
    blob = bucket.blob(object_name)
    blob.upload_from_filename(local_file)

def main():
    bucket = "green-taxi-bucket"  # << Deinen Bucketnamen hier eintragen
    base_url = "https://d37ci6vzurychx.cloudfront.net/trip-data"
    
    for month in [1, 2, 3]:
        file_name = f"green_tripdata_2025-{month:02}.parquet"
        url = f"{base_url}/{file_name}"
        local_path = f"./data/{file_name}"

        # Herunterladen
        os.system(f"wget {url} -O {local_path}")
        
        # Hochladen zu GCS
        upload_to_gcs(bucket, f"green_taxi/{file_name}", local_path)

if __name__ == "__main__":
    main()