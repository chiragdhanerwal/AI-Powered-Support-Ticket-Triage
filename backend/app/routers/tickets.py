from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas import TicketRequest, TicketResponse
from ..services.ticket_service import analyze_and_persist, list_tickets

router = APIRouter(prefix="/tickets", tags=["tickets"])


@router.post("/analyze", response_model=TicketResponse, status_code=201)
def analyze_ticket(payload: TicketRequest, db: Session = Depends(get_db)):
    """Analyze a support ticket message and persist the result."""
    try:
        return analyze_and_persist(payload.message, db)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))


@router.get("", response_model=list[TicketResponse])
def get_tickets(limit: int = 50, db: Session = Depends(get_db)):
    """Return the latest analyzed tickets (default 50, max 200)."""
    limit = min(limit, 200)
    return list_tickets(db, limit=limit)
