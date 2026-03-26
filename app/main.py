from fastapi import FastAPI
from typing import List
from .models import Post
from .ranking import rank_posts

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Smart Feed Ranking API is running"}

@app.post("/rank-feed")
def rank_feed(posts: List[Post]):
    ranked_posts = rank_posts(posts)
    return ranked_posts