from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import collections, configurations, tags, search, github

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Claude Code Collections Manager",
    description="API for managing Claude Code configurations",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(collections.router, prefix="/api/collections", tags=["collections"])
app.include_router(configurations.router, prefix="/api/configurations", tags=["configurations"])
app.include_router(tags.router, prefix="/api/tags", tags=["tags"])
app.include_router(search.router, prefix="/api/search", tags=["search"])
app.include_router(github.router, prefix="/api/github", tags=["github"])

@app.get("/api/health")
def health_check():
    return {"status": "healthy", "service": "claude-code-collections"}

@app.get("/")
def root():
    return {"message": "Claude Code Collections Manager API", "docs": "/docs"}
