from sqlalchemy import Column, Integer, String, ForeignKey, Boolean, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from ..database import Base

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    tg_post_id = Column(String, nullable=False, unique=True)
    tg_channel_id = Column(String, ForeignKey("channels.tg_id"), nullable=False)
    text = Column(String, nullable=True)
    raw_html = Column(String, nullable=True)
    published_at = Column(DateTime, nullable=False)
    scraped_at = Column(DateTime, nullable=False)
    views = Column(Integer, nullable=False, default=0)
    has_media = Column(Boolean, nullable=False)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    media = relationship("Media", back_populates="post")
    channel = relationship("Channel", back_populates="posts")

    def __repr__(self):
        return f"<Post(id={self.id}, tg_post_id={self.tg_post_id})>"