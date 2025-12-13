from pydantic import BaseModel, Field


class MediaBase(BaseModel):
    post_id: int = Field(..., description="Post ID")
    media_type: str = Field(..., description="Media Type")
    url: str = Field(..., description="Media URL")

class MediaCreate(MediaBase):
    pass

class MediaResponse(MediaBase):
    class Config:
        from_attributes = True