import pandas as pd
from datetime import datetime
from app.models.speed_record import SpeedRecord
from app.ingestion.time_periods import get_period_id


# def load_speed_records(db,file_path:str):
#     "Load speed records from a CSV file into the database."
    
#     df = pd.read_parquet(file_path)
#     records = []

#     for _, row in df.iterrows():
#         ts = pd.to_datetime(row['timestamp'])

#         records.append(SpeedRecord(
#             link_id=row['link_id'],
#             timestamp=ts,
#             speed=row['speed'],
#             day_of_week=ts.day_name(),
#             period_id = get_period_id(ts)
#             )
#         )

#     db.bulk_save_objects(records)
#     db.commit() 

def load_speed_records(db, file_path: str):
    df = pd.read_parquet(file_path)

    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df["day_of_week"] = df["timestamp"].dt.day_name()
    df["period_id"] = df["timestamp"].apply(get_period_id) # bit of a hack, but it works, not vetorized but sacrificing some performance for simplicity
    

    records = df.to_dict(orient="records")

    db.execute(
        SpeedRecord.__table__.insert(),
        records
    )

    db.commit()