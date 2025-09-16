
from pydantic import BaseModel

class PostBase(BaseModel):
    title: str
    body: str
    userId: int

class Post(PostBase):
    id: int

    class Config:
        orm_mode = True
