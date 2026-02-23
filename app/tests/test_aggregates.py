from datetime import datetime
from shapely.geometry import LineString
from geoalchemy2.shape import from_shape

from app.models.link import Link
from app.models.speed_record import SpeedRecord


def seed_data(db):
    link = Link(
        link_id=1,
        road_name="Test Road",
        length=1.0,
        geometry=from_shape(
            LineString([(-81.7, 30.2), (-81.6, 30.3)]),
            srid=4326
        )
    )

    db.add(link)
    db.commit()

    speeds = [
        SpeedRecord(
            link_id=1,
            timestamp=datetime(2024, 1, 1, 8, 0),
            speed=30,
            day_of_week="Monday",
            period_id=3  # AM Peak
        ),
        SpeedRecord(
            link_id=1,
            timestamp=datetime(2024, 1, 1, 8, 30),
            speed=40,
            day_of_week="Monday",
            period_id=3
        )
    ]

    db.add_all(speeds)
    db.commit()


def test_aggregates_returns_average(client, db):
    seed_data(db)

    response = client.get(
        "/aggregates/",
        params={
            "day": "Monday",
            "period": "AM Peak"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["link_id"] == 1
    assert data[0]["average_speed"] == 35.0
    assert "geometry" in data[0]

def test_single_link_aggregate_success(client, db):
    seed_data(db)

    response = client.get(
        "/aggregates/1",
        params={"day": "Monday", "period": "AM Peak"},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["link_id"] == 1
    assert data["average_speed"] == 35.0


def test_single_link_not_found(client, db):
    seed_data(db)

    response = client.get(
        "/aggregates/999",
        params={"day": "Monday", "period": "AM Peak"},
    )

    assert response.status_code == 404


def test_invalid_period_returns_400(client, db):
    seed_data(db)

    response = client.get(
        "/aggregates/1",
        params={"day": "Monday", "period": "Invalid Period"},
    )

    assert response.status_code == 400