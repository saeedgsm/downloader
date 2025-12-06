"""
File management utilities
"""
import os
from pathlib import Path
from typing import List, Optional
from app.config import Config


class FileManager:
    """
    File management utility class
    Handles file operations following Single Responsibility Principle
    """
    
    def __init__(self):
        self.config = Config.get_instance()
    
    def get_download_path(self, filename: str) -> Path:
        """Get full path for download file"""
        return self.config.DOWNLOADS_DIR / filename
    
    def get_video_path(self, filename: str) -> Path:
        """Get full path for video file"""
        return self.config.VIDEOS_DIR / filename
    
    def file_exists(self, filepath: Path) -> bool:
        """Check if file exists"""
        return filepath.exists() and filepath.is_file()
    
    def get_file_size(self, filepath: Path) -> Optional[int]:
        """Get file size in bytes"""
        if self.file_exists(filepath):
            return filepath.stat().st_size
        return None
    
    def list_downloads(self) -> List[dict]:
        """List all downloaded files"""
        files = []
        for file_path in self.config.DOWNLOADS_DIR.iterdir():
            if file_path.is_file():
                files.append({
                    "name": file_path.name,
                    "size": file_path.stat().st_size,
                    "path": str(file_path)
                })
        return files
    
    def list_videos(self) -> List[dict]:
        """List all video files"""
        videos = []
        for file_path in self.config.VIDEOS_DIR.iterdir():
            if file_path.is_file() and file_path.suffix.lower() in self.config.ALLOWED_VIDEO_EXTENSIONS:
                videos.append({
                    "name": file_path.name,
                    "size": file_path.stat().st_size,
                    "path": str(file_path),
                    "extension": file_path.suffix
                })
        return videos
    
    def delete_file(self, filepath: Path) -> bool:
        """Delete a file"""
        try:
            if self.file_exists(filepath):
                filepath.unlink()
                return True
            return False
        except Exception:
            return False
    
    def is_video_file(self, filename: str) -> bool:
        """Check if file is a video file"""
        return Path(filename).suffix.lower() in self.config.ALLOWED_VIDEO_EXTENSIONS

