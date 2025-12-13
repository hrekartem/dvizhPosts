from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List

from sqlalchemy.testing.pickleable import User

from ..database import get_db
from ..services.channel_services import ChannelService
from ..schemas.channel import ChannelResponse, ChannelCreate

router = APIRouter(
    prefix="/api/channels",
    tags=["channels"],
)

@router.get("", response_model=List[ChannelResponse], status_code=status.HTTP_200_OK)
def get_channels(db: Session = Depends(get_db)):
    service = ChannelService(db=db)
    return service.get_all_channels()

@router.get("/{tg_id}", response_model=ChannelResponse, status_code=status.HTTP_200_OK)
def get_channel_by_id(tg_id: str, db: Session = Depends(get_db)):
    service = ChannelService(db=db)
    return service.get_channel_by_id(tg_id)

@router.post("", response_model=ChannelResponse, status_code=status.HTTP_201_CREATED)
def create_channel(channel_data: ChannelCreate, db: Session = Depends(get_db)):
    service = ChannelService(db=db)
    return service.create_channel(channel_data)
