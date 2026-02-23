from pydantic import BaseModel
from typing import List


class SpatialFilterRequest(BaseModel):
    bbox: List[float]  # [xmin, ymin, xmax, ymax]
    period: str
    day: str