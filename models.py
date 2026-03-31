from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base
from datetime import datetime, timezone

Base = declarative_base()

class UserActionLog(Base):
    __tablename__ = "user_action_log"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    action_type = Column(String(50))
    target_id = Column(Integer)
    category = Column(String(50))
    created_at = Column(DateTime, default=datetime.now(timezone.utc))