import json
from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Text
from .database import Base


class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True)
    message = Column(Text, nullable=False)
    category = Column(String(50), nullable=False)
    priority = Column(String(5), nullable=False)
    is_urgent = Column(Boolean, default=False)
    confidence = Column(Float, nullable=False)
    keywords = Column(Text, default="[]")   # JSON-serialized list
    signals = Column(Text, default="[]")    # JSON-serialized list
    created_at = Column(DateTime, default=datetime.utcnow)

    def set_keywords(self, kws: list[str]):
        self.keywords = json.dumps(kws)

    def get_keywords(self) -> list[str]:
        return json.loads(self.keywords or "[]")

    def set_signals(self, sigs: list[str]):
        self.signals = json.dumps(sigs)

    def get_signals(self) -> list[str]:
        return json.loads(self.signals or "[]")
