from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_db
from ..models import Subscriber
from .schemas import SubscribeRequest, SubscribeResponse


router = APIRouter(prefix="/subscribe", tags=["subscriptions"])


@router.post("", response_model=SubscribeResponse)
async def subscribe(payload: SubscribeRequest, db: AsyncSession = Depends(get_db)):
    existing = await db.execute(select(Subscriber).where(Subscriber.email == payload.email))
    sub = existing.scalar_one_or_none()
    if sub:
        sub.topics = payload.topics
        sub.companies = payload.companies
        sub.frequency = payload.frequency
        sub.is_active = True
    else:
        sub = Subscriber(
            email=payload.email,
            topics=payload.topics,
            companies=payload.companies,
            frequency=payload.frequency,
        )
        db.add(sub)

    await db.commit()
    await db.refresh(sub)
    return SubscribeResponse(status="ok", subscriber_id=sub.id)
