from app.core.database import SessionLocal
from app.ingestion.link_loader import load_links
from app.ingestion.speed_loader import load_speed_records

LINK_PATH = "data/link_info.parquet.gz"
SPEED_PATH = "data/duval_jan1_2024.parquet.gz"

batch_size = 5000

def main():
    db = SessionLocal()

    print("Loading links...")
    load_links(db, LINK_PATH)

    print("Loading speed records...")
    load_speed_records(db, SPEED_PATH)

    db.close()

if __name__ == "__main__":
    main()