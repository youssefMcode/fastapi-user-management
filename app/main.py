from fastapi import FastAPI

from app.database import client
from app.routes.auth import router as auth_router
from app.routes.users import router as users_router
from app.routes.stats import router as stats_router


app = FastAPI(
    title="User Management API",
    description="Authentication and user management system",
    version="1.0.0",
)


app.include_router(auth_router)
app.include_router(users_router)
app.include_router(stats_router)


@app.get("/")
def root():
    return {"message": "User Management API is running"}


@app.get("/health")
def health_check():
    try:
        client.admin.command("ping")

        return {
            "status": "healthy",
            "database": "connected",
        }

    except Exception as error:
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(error),
        }