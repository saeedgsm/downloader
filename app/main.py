"""
Main FastAPI application
Following Dependency Inversion Principle
"""
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
from app.routers import download, stream
from app.config import Config

# Initialize config
config = Config.get_instance()

# Create FastAPI app
app = FastAPI(
    title="Downloader & Video Streamer",
    description="سیستم دانلود و استریم ویدیو برای سرور CapRover",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(download.router)
app.include_router(stream.router)

# Serve static files
if config.STATIC_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(config.STATIC_DIR)), name="static")

# Serve frontend
@app.get("/")
async def read_root():
    """Serve main page"""
    index_path = config.STATIC_DIR / "index.html"
    if index_path.exists():
        return FileResponse(index_path)
    return {"message": "Downloader & Video Streamer API", "version": "1.0.0"}


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "downloads_dir": str(config.DOWNLOADS_DIR),
        "videos_dir": str(config.VIDEOS_DIR)
    }

