from sqlalchemy.orm import Session
from typing import List, Optional

from ..models.channel import Channel
from ..schemas.channel import ChannelCreate

class ChannelRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self) -> List[Channel]:
        return self.db.query(Channel).scalar().all()

    def get_channel_by_id(self, channel_tg_id: str) -> Optional[Channel]:
        return self.db.query(Channel).filter(Channel.tg_id == channel_tg_id).scalar().first()

    def get_channel_by_username(self, tg_username: str) -> Optional[Channel]:
        return self.db.query(Channel).filter(Channel.tg_username == tg_username).scalar().first()

    def create_channel(self, channel_data: ChannelCreate) -> Channel:
        db_channel = Channel(**channel_data.model_dump())
        self.db.add(db_channel)
        self.db.commit()
        self.db.refresh(db_channel)
        return db_channel