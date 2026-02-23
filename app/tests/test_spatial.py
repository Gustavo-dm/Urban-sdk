from datetime import datetime
from shapely.geometry import LineString
from geoalchemy2.shape import from_shape

from app.models.link import Link
from app.models.speed_record import SpeedRecord


def seed_spatial_data(db):
    # Link dentro do bbox
    link1 = Link(
        link_id=1,
        road_name="Inside Road",
        length=1.0,
        geometry=from_shape(
            LineString([(-81.7, 30.2), (-81.6, 30.3)]),
            srid=4326
        )
    )

    # Link fora do bbox
    link2 = Link(
        link_id=2,
        road_name="Outside Road",
        length=1.0,
        geometry=from_shape(
            LineString([(-80.0, 29.0), (-80.1, 29.1)]),
            srid=4326
        )
    )

    db.add_all([link1, link2])
    db.commit()

    db.add(SpeedRecord(
        link_id=1,
        timestamp=datetime(2024, 1, 1, 8, 0),
        speed=30,
        day_of_week="Monday",
        period_id=3,
    ))

    db.add(SpeedRecord(
        link_id=2,
        timestamp=datetime(2024, 1, 1, 8, 0),
        speed=50,
        day_of_week="Monday",
        period_id=3,
    ))

    db.commit()


def test_spatial_filter(client, db):
    seed_spatial_data(db)

    response = client.post(
        "/aggregates/spatial_filter/",
        json={
            "bbox": [-81.8, 30.1, -81.5, 30.4],
            "period": "AM Peak",
            "day": "Monday"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["link_id"] == 1