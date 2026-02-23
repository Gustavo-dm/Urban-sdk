import json
from sqlalchemy import func
from app.models.link import Link
from app.models.speed_record import SpeedRecord
from app.utils.period_mapper import get_period_id_from_name


class AggregationService:

    def __init__(self, db):
        self.db = db

    def get_aggregates(self, day: str, period_name: str):
        period_id = get_period_id_from_name(period_name)

        query = (
            self.db.query(
                Link.link_id,
                Link.road_name,
                Link.length,
                func.avg(SpeedRecord.speed).label("average_speed"),
                func.ST_AsGeoJSON(Link.geometry).label("geometry"),
            )
            .join(SpeedRecord, Link.link_id == SpeedRecord.link_id)
            .filter(
                SpeedRecord.day_of_week == day,
                SpeedRecord.period_id == period_id,
            )
            .group_by(Link.link_id, Link.road_name, Link.length, Link.geometry)
        )

        results = query.all()

        response = []

        for row in results:
            response.append(
                {
                    "link_id": row.link_id,
                    "road_name": row.road_name,
                    "length": row.length,
                    "average_speed": float(row.average_speed),
                    "geometry": json.loads(row.geometry),
                }
            )

        return response
    
    def get_link_aggregate(self, link_id: int, day: str, period_name: str):
        period_id = get_period_id_from_name(period_name)

        query = (
            self.db.query(
                Link.link_id,
                Link.road_name,
                Link.length,
                func.avg(SpeedRecord.speed).label("average_speed"),
                func.ST_AsGeoJSON(Link.geometry).label("geometry"),
            )
            .join(SpeedRecord, Link.link_id == SpeedRecord.link_id)
            .filter(
                Link.link_id == link_id,
                SpeedRecord.day_of_week == day,
                SpeedRecord.period_id == period_id,
            )
            .group_by(Link.link_id, Link.road_name, Link.length, Link.geometry)
        )

        result = query.first()

        if not result:
            return None

        return {
            "link_id": result.link_id,
            "road_name": result.road_name,
            "length": result.length,
            "average_speed": float(result.average_speed),
            "geometry": json.loads(result.geometry),
        }
    
    def get_links_by_bbox(self, bbox, period_name: str, day: str):
        period_id = get_period_id_from_name(period_name)

        xmin, ymin, xmax, ymax = bbox

        envelope = func.ST_MakeEnvelope(xmin, ymin, xmax, ymax, 4326)

        query = (
            self.db.query(
                Link.link_id,
                Link.road_name,
                Link.length,
                func.avg(SpeedRecord.speed).label("average_speed"),
                func.ST_AsGeoJSON(Link.geometry).label("geometry"),
            )
            .join(SpeedRecord, Link.link_id == SpeedRecord.link_id)
            .filter(
                SpeedRecord.day_of_week == day,
                SpeedRecord.period_id == period_id,
                func.ST_Intersects(Link.geometry, envelope)
            )
            .group_by(
                Link.link_id,
                Link.road_name,
                Link.length,
                Link.geometry
            )
        )

        results = query.all()

        return [
            {
                "link_id": row.link_id,
                "road_name": row.road_name,
                "length": row.length,
                "average_speed": float(row.average_speed),
                "geometry": json.loads(row.geometry),
            }
            for row in results
        ]