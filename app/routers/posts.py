
import json
from typing import List, Optional

import httpx
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app import schemas
from app.schemas.user import User
from app.services import auth, redis
from app.models.database import SessionLocal

from app.schemas.post import Post

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("", response_model=List[Post])
async def read_posts(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
    search: Optional[str] = None,
    current_user: User= Depends(auth.get_current_user),
):
    """
    Fetch posts with pagination and search.
    - **skip**: number of posts to skip
    - **limit**: number of posts to return
    - **search**: search query to filter posts by title
    """
    redis_key = f"posts_{skip}_{limit}_{search}"
    cached_posts = redis.r.get(redis_key)
    if cached_posts:
        return json.loads(cached_posts)

    async def get_posts():
        async with httpx.AsyncClient() as client:
            response = await client.get("https://jsonplaceholder.typicode.com/posts")
            if response.status_code != 200:
                raise HTTPException(status_code=500, detail="Error fetching posts")
            return response.json()

    posts = await get_posts()

    if search:
        posts = [post for post in posts if search.lower() in post["title"].lower()]

    paginated_posts = posts[skip : skip + limit]

    redis.r.set(redis_key, json.dumps(paginated_posts), ex=60)

    return paginated_posts


@router.get("/{id}", response_model=Post)
async def read_post(
    id: int,
    current_user: schemas.user.User = Depends(auth.get_current_user)
):
    """
    Fetch a single post by id.
    """
    async with httpx.AsyncClient() as client:
        response = await client.get(f"https://jsonplaceholder.typicode.com/posts/{id}")
        if response.status_code != 200:
            raise HTTPException(status_code=404, detail="Post not found")
        return response.json()
