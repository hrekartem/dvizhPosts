from pydantic import BaseModel, Field

class ChannelBase(BaseModel):
    tg_id: str = Field(..., description="Telegram ID")
    tg_username: str = Field(..., description="Telegram username")
    tg_title: str = Field(..., description="Telegram title")
    tg_description: str = Field(..., description="Telegram description")
    avatar_url: str = Field(..., description="Avatar URL")

class ChannelCreate(ChannelBase):
    pass

class ChannelResponse(ChannelBase):
    subscribers: int = Field(..., description="Subscribers")

    class Config:
        from_attributes = True