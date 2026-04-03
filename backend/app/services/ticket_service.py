import json
from sqlalchemy.orm import Session
from ..models import Ticket
from ..schemas import TicketResponse
from ..analyzer.engine import analyze


def analyze_and_persist(message: str, db: Session) -> TicketResponse:
    """Analyze a ticket message and persist result to DB."""
    result = analyze(message)

    ticket = Ticket(
        message=message,
        category=result.category,
        priority=result.priority,
        is_urgent=result.is_urgent,
        confidence=result.confidence,
    )
    ticket.set_keywords(result.keywords)
    ticket.set_signals(result.signals)

    db.add(ticket)
    db.commit()
    db.refresh(ticket)

    return _to_response(ticket)


def list_tickets(db: Session, limit: int = 50) -> list[TicketResponse]:
    """Retrieve latest tickets from DB."""
    tickets = (
        db.query(Ticket)
        .order_by(Ticket.created_at.desc())
        .limit(limit)
        .all()
    )
    return [_to_response(t) for t in tickets]


def _to_response(ticket: Ticket) -> TicketResponse:
    return TicketResponse(
        id=ticket.id,
        message=ticket.message,
        category=ticket.category,
        priority=ticket.priority,
        is_urgent=ticket.is_urgent,
        confidence=ticket.confidence,
        keywords=ticket.get_keywords(),
        signals=ticket.get_signals(),
        created_at=ticket.created_at,
    )
