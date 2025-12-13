from sqlalchemy.orm import Session
from typing import List

from ..models import Channel
from ..repositories.channel_repository import ChannelRepository
from ..schemas.channel import ChannelCreate, ChannelResponse
from fastapi import HTTPException, status

class ChannelService:
    def __init__(self, db: Session):
        self.repository = ChannelRepository(db=db)

    def get_all_channels(self) -> List[ChannelResponse]:
        channels = self.repository.get_all()
        return [ChannelResponse.model_validate(cha) for cha in channels]

    def get_channel_by_id(self, channel_id: str) -> ChannelResponse:
        channel = self.repository.get_channel_by_id(channel_id)
        if not channel:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Channel with ID {channel_id} not found")

        return ChannelResponse.model_validate(channel)

    def get_channel_by_username(self, channel_name: str) -> ChannelResponse:
        channel = self.repository.get_channel_by_username(channel_name)
        if not channel:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Channel with ID {channel_id} not found")

        return ChannelResponse.model_validate(channel)

    def create_channel(self, channel_create: ChannelCreate) -> ChannelResponse:
        channel = self.repository.create_channel(channel_create)
        return ChannelResponse.model_validate(channel)

