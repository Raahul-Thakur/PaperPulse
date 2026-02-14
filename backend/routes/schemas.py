from datetime import datetime
from pydantic import BaseModel, EmailStr, Field
from typing import Dict, List, Optional


class PaperResponse(BaseModel):
    id: str
    title: str
    authors: List[str]
    abstract: Optional[str]
    full_text: Optional[str]
    source: str
    url: str
    publication_date: datetime
    tags: List[str]
    summary: Optional[Dict]
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True


class PaginatedPapers(BaseModel):
    items: List[PaperResponse]
    page: int
    page_size: int
    total: int


class SubscribeRequest(BaseModel):
    email: EmailStr
    topics: List[str] = Field(default_factory=list)
    companies: List[str] = Field(default_factory=list)
    frequency: str = Field(default="daily", regex="^(daily|instant)$")


class SubscribeResponse(BaseModel):
    status: str
    subscriber_id: str
