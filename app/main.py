
from fastapi import FastAPI
from app.routers import auth, profile, posts, admin

app = FastAPI()

app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
app.include_router(profile.router, prefix="/api/v1/profile", tags=["profile"])
app.include_router(posts.router, prefix="/api/v1/posts", tags=["posts"])
app.include_router(admin.router, prefix="/api/v1/admin", tags=["admin"])

@app.get("/")
def read_root():
    return {"Hello": "World"}
