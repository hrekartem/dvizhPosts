from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime
from sqlalchemy.orm import relationship
import datetime
from ..database import Base

class Channel(Base):
    __tablename__ = "channels"

    id = Column(Integer, primary_key=True)
    tg_id = Column(String, unique=True, nullable=False, index=True, comment="ID канала в Telegram")
    tg_username = Column(String, unique=True, nullable=False, index=True, comment="Username канала")
    tg_title = Column(String, nullable=False, comment="Название канала")
    tg_description = Column(Text, nullable=True, comment="Описание канала")
    country_id = Column(Integer, ForeignKey("countries.id"), nullable=True, comment="Страна канала")
    avatar_url = Column(String, nullable=True, comment="Аватар канала")
    subscribers = Column(Integer, nullable=False, default=0, comment="Количество подписчиков")
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow, comment="Дата создания записи")
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow, comment="Дата обновления записи")

    # Связи
    country = relationship("Countries", back_populates="channels")
    posts = relationship("Post", back_populates="channel")

    def __repr__(self):
        return f"<Channel {self.tg_id}, tg_id: {self.tg_id}>"