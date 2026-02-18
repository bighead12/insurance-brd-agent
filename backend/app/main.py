from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .api.routes import auth_router, projects_router, brd_router
from .database import init_db
from .core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    description="Insurance BRD Requirement Solicitation Agent",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/api")
app.include_router(projects_router, prefix="/api")
app.include_router(brd_router, prefix="/api")


@app.on_event("startup")
async def startup_event():
    init_db()


@app.get("/")
def root():
    return {"name": settings.APP_NAME, "version": "1.0.0", "status": "running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
