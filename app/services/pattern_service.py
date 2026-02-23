from sqlalchemy import func, distinct
from app.models.speed_record import SpeedRecord
from app.models.link import Link
from app.utils.period_mapper import get_period_id_from_name


class PatternService:

    def __init__(self, db):
        self.db = db

    def get_slow_links(self, period_name: str, threshold: float, min_days: int):
        period_id = get_period_id_from_name(period_name)

        # Subquery: média por link por dia
        subquery = (
            self.db.query(
                SpeedRecord.link_id,
                SpeedRecord.day_of_week,
                func.avg(SpeedRecord.speed).label("avg_speed"),
            )
            .filter(SpeedRecord.period_id == period_id)
            .group_by(SpeedRecord.link_id, SpeedRecord.day_of_week)
        ).subquery()

        # Query principal
        query = (
            self.db.query(
                subquery.c.link_id,
                func.count(distinct(subquery.c.day_of_week)).label("slow_days"),
            )
            .filter(subquery.c.avg_speed < threshold)
            .group_by(subquery.c.link_id)
            .having(func.count(distinct(subquery.c.day_of_week)) >= min_days)
        )

        results = query.all()

        return [
            {
                "link_id": row.link_id,
                "slow_days": row.slow_days,
            }
            for row in results
        ]