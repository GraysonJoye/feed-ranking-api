from typing import List
from .models import Post

def calculate_score(post: Post) -> float:
    engagement = (post.likes * 1) + (post.saves * 3) + (post.comments * 2)
    freshness = 1 / (post.created_at + 1)
    score = engagement * freshness
    return round(score, 2)

def rank_posts(posts: List[Post]):
    ranked = sorted(posts, key=lambda post: calculate_score(post), reverse=True)

    ranked_with_scores = []
    for post in ranked:
        ranked_with_scores.append({
            "id": post.id,
            "title": post.title,
            "likes": post.likes,
            "saves": post.saves,
            "comments": post.comments,
            "created_at": post.created_at,
            "score": calculate_score(post)
        })

    return ranked_with_scores