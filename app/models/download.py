"""
Data models for download management
"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from enum import Enum


class DownloadStatus(str, Enum):
    """Download status enumeration"""
    PENDING = "pending"
    ACTIVE = "active"
    PAUSED = "paused"
    COMPLETE = "complete"
    ERROR = "error"
    REMOVED = "removed"


class DownloadRequest(BaseModel):
    """Request model for adding a new download"""
    url: str
    filename: Optional[str] = None
    max_connections: Optional[int] = None
    max_speed: Optional[str] = None


class DownloadInfo(BaseModel):
    """Download information model"""
    gid: str
    url: str
    filename: Optional[str] = None
    status: DownloadStatus
    total_length: Optional[int] = None
    completed_length: int = 0
    download_speed: Optional[int] = None
    upload_speed: Optional[int] = None
    connections: Optional[int] = None
    error_message: Optional[str] = None
    created_at: datetime
    completed_at: Optional[datetime] = None
    
    class Config:
        use_enum_values = True


class DownloadResponse(BaseModel):
    """Response model for download operations"""
    success: bool
    message: str
    data: Optional[DownloadInfo] = None

