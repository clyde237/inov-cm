from sqlalchemy import Column, Integer, String, Boolean, DateTime
from database import Base
from datetime import datetime, timezone

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    is_active = Column(Boolean, default=True)

class Settings(Base):
    __tablename__ = "settings"
    id = Column(Integer, primary_key=True, index=True)
    openrouter_key = Column(String, nullable=True)
    getlate_key = Column(String, nullable=True)


class Content(Base):
    __tablename__ = "contents"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    content = Column(String)  # Le texte du post
    department = Column(String)  # Inov Tech, CGA, etc.
    platform = Column(String)  # Facebook, LinkedIn
    status = Column(String, default="Brouillon")  # Brouillon, Programmé, Publié
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))  # Date de création