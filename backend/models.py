import datetime as dt
import uuid
from sqlalchemy import JSON, Boolean, Column, DateTime, Index, String, Text, UniqueConstraint
from sqlalchemy.dialects.postgresql import ARRAY
from .database import Base


class Paper(Base):
    __tablename__ = "papers"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    external_id = Column(String, nullable=True)
    title = Column(String(1024), nullable=False)
    authors = Column(ARRAY(String), nullable=False, default=list)
    abstract = Column(Text, nullable=True)
    full_text = Column(Text, nullable=True)
    source = Column(String(128), nullable=False)
    url = Column(String(2048), nullable=False)
    publication_date = Column(DateTime(timezone=True), nullable=False)
    tags = Column(ARRAY(String), nullable=False, default=list)
    summary = Column(JSON, nullable=True)
    content_hash = Column(String(64), nullable=False)
    created_at = Column(DateTime(timezone=True), nullable=False, default=dt.datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=dt.datetime.utcnow, onupdate=dt.datetime.utcnow)

    __table_args__ = (
        UniqueConstraint("source", "external_id", name="uq_source_external_id"),
        UniqueConstraint("source", "url", name="uq_source_url"),
        UniqueConstraint("content_hash", name="uq_content_hash"),
        Index("ix_papers_source", "source"),
        Index("ix_papers_publication_date", "publication_date"),
    )


class Subscriber(Base):
    __tablename__ = "subscribers"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String(320), nullable=False, unique=True, index=True)
    topics = Column(ARRAY(String), nullable=False, default=list)
    companies = Column(ARRAY(String), nullable=False, default=list)
    frequency = Column(String(32), nullable=False, default="daily")
    is_active = Column(Boolean, nullable=False, default=True)
    last_notified_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=dt.datetime.utcnow)
    updated_at = Column(DateTime(timezone=True), nullable=False, default=dt.datetime.utcnow, onupdate=dt.datetime.utcnow)


Index("ix_papers_tags", Paper.tags, postgresql_using="gin")
