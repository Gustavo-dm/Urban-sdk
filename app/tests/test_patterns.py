from datetime import datetime
from shapely.geometry import LineString
from geoalchemy2.shape import from_shape

from app.models.link import Link
from app.models.speed_record import SpeedRecord


def seed_pattern_data(db):
    link = Link(
        link_id=1,
        road_name="Slow Road",
        length=1.0,
        geometry=from_shape(
            LineString([(-81.7, 30.2), (-81.6, 30.3)]),
            srid=4326
        )
    )
    db.add(link)
    db.commit()

    # Monday slow
    db.add(SpeedRecord(
        link_id=1,
        timestamp=datetime(2024, 1, 1, 8, 0),
        speed=10,
        day_of_week="Monday",
        period_id=3,
    ))

    # Tuesday slow
    db.add(SpeedRecord(
        link_id=1,
        timestamp=datetime(2024, 1, 2, 8, 0),
        speed=12,
        day_of_week="Tuesday",
        period_id=3,
    ))

    # Wednesday fast
    db.add(SpeedRecord(
        link_id=1,
        timestamp=datetime(2024, 1, 3, 8, 0),
        speed=50,
        day_of_week="Wednesday",
        period_id=3,
    ))

    db.commit()


def test_slow_links_pattern(client, db):
    seed_pattern_data(db)

    response = client.get(
        "/patterns/slow_links/",
        params={
            "period": "AM Peak",
            "threshold": 20,
            "min_days": 2,
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["link_id"] == 1