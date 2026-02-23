from sqlalchemy import Column, Integer, String, BigInteger, Float,ForeignKey,TIMESTAMP
from geoalchemy2 import Geometry
from sqlalchemy.orm import relationship
from app.core.database import Base

class SpeedRecord(Base):
    __tablename__ = "speed_records"
    __table_args__ = {'schema': 'traffic'}

    id = Column(Integer, primary_key=True, index=True)
    link_id = Column(BigInteger,ForeignKey('traffic.links.link_id'),nullable=False, index=True,)
    timestamp = Column(TIMESTAMP(timezone =True), nullable=False, index=True)
    speed = Column(Float,nullable=False)
    day_of_week = Column(String(20), nullable=False)
    period_id = Column(Integer, nullable=False)
    link = relationship("Link", back_populates="speed_records")