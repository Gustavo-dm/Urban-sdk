from sqlalchemy import Column, Integer, String, BigInteger, Float
from geoalchemy2 import Geometry
from sqlalchemy.orm import relationship
from app.core.database import Base


class Link(Base):
    __tablename__ = "links"
    __table_args__ = {'schema': 'traffic'}

    id = Column(Integer, primary_key=True, index=True)
    link_id = Column(BigInteger, unique=True, nullable=False, index=True)
    road_name = Column(String(255), index=True)

    length = Column(Float)

    geometry = Column(
        Geometry(geometry_type='LINESTRING', srid=4326, nullable=False))

    speed_records = relationship("SpeedRecord", back_populates="link",cascade="all, delete-orphan")