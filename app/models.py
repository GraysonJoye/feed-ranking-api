from pydantic import BaseModel

class Post(BaseModel):
    id: int
    title: str
    likes: int
    saves: int
    comments: int
    created_at: int