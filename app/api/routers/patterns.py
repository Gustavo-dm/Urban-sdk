from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.services.pattern_service import PatternService

router = APIRouter(prefix="/patterns", tags=["patterns"])


@router.get("/slow_links/")
def slow_links(
    period: str,
    threshold: float,
    min_days: int,
    db: Session = Depends(get_db),
):
    try:
        service = PatternService(db)
        return service.get_slow_links(period, threshold, min_days)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))