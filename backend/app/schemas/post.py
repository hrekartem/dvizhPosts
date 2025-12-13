from datetime import datetime

from pydantic import BaseModel, Field
from typing import Optional

from .channel import ChannelResponse
from .media import MediaResponse


class PostBase(BaseModel):
    tg_post_id: str = Field(..., description="The unique identifier of the post")
    tg_channel_id: str = Field(..., description="The unique identifier of the channel")
    text: Optional[str] = Field(None, description="The text of the post")
    raw_html: Optional[str] = Field(None, description="The raw html of the post")
    published_at: datetime = Field(..., description="The date and time the post was published")
    views: int = Field(..., gt=0, description="The number of views")
    has_media: bool = Field(..., description="Has media")

class PostCreate(PostBase):
    pass

class PostResponse(BaseModel):
    tg_post_id: str = Field(..., description="The unique identifier of the post")
    text: Optional[str] = Field(None, description="The text of the post")
    published_at: datetime = Field(..., description="The date and time the post was published")
    views: int = Field(..., gt=0, description="The number of views")
    media: list[MediaResponse] = Field(..., description="The media of the post")
    channel: ChannelResponse = Field(..., description="The channel details")
    class Config:
        form_attributes = True

class PostListResponse(BaseModel):
    posts: list[PostResponse] = Field(..., description="The list of posts")
    int: int = Field(..., description="The total number of posts")
