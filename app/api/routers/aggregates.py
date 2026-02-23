from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.schemas.spatial import SpatialFilterRequest


from app.api.deps import get_db
from app.services.aggregation_service import AggregationService

router = APIRouter(prefix="/aggregates", tags=["aggregates"])


@router.get("/")
def get_aggregates(day: str, period: str, db: Session = Depends(get_db)):
    try:
        service = AggregationService(db)
        return service.get_aggregates(day, period)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    

@router.get("/{link_id}")
def get_link_aggregate(
    link_id: int,
    day: str,
    period: str,
    db: Session = Depends(get_db),
):
    try:
        service = AggregationService(db)
        result = service.get_link_aggregate(link_id, day, period)

        if not result:
            raise HTTPException(status_code=404, detail="Link not found")

        return result

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    

@router.post("/spatial_filter/")
def spatial_filter(
    payload: SpatialFilterRequest,
    db: Session = Depends(get_db),
):
    try:
        service = AggregationService(db)
        return service.get_links_by_bbox(
            payload.bbox,
            payload.period,
            payload.day,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))