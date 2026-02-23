import pandas as pd
from shapely import wkt
from geoalchemy2.shape import from_shape
from app.models.link import Link


def load_links(db,file_path:str):
    
    "Load links from a CSV file into the database."
    
    df = pd.read_parquet(file_path)
    links = []
    for _, row in df.iterrows():
        geom = wkt.loads(row['geometry'])
        links.append(Link(
            link_id=row['link_id'],
            road_name=row['road_name'],
            length=row['length'],
            geometry=from_shape(geom, srid=4326)
            )
        )
    db.bulk_save_objects(links)
    db.commit()