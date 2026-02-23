from app.core.database import engine, base
from app.models.link import Link
from app.models.speed_record import SpeedRecord

Base.metadata.create_all(bind=engine)