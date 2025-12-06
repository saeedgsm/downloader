"""
Download API router
"""
from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from app.models.download import DownloadRequest, DownloadResponse, DownloadInfo
from app.services.download_service import DownloadService
from app.utils.file_manager import FileManager

router = APIRouter(prefix="/api/downloads", tags=["Downloads"])

download_service = DownloadService()
file_manager = FileManager()


@router.post("/add", response_model=DownloadResponse)
async def add_download(request: DownloadRequest):
    """Add a new download task"""
    try:
        download_info = await download_service.add_download(request)
        return DownloadResponse(
            success=True,
            message="Download added successfully",
            data=download_info
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/list", response_model=List[DownloadInfo])
async def list_downloads():
    """Get all downloads"""
    try:
        downloads = await download_service.get_all_downloads()
        return downloads
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{gid}", response_model=DownloadInfo)
async def get_download(gid: str):
    """Get download information by GID"""
    try:
        download_info = await download_service.get_download_info(gid)
        return download_info
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/{gid}/pause")
async def pause_download(gid: str):
    """Pause a download"""
    success = await download_service.pause_download(gid)
    if success:
        return {"success": True, "message": "Download paused"}
    raise HTTPException(status_code=400, detail="Failed to pause download")


@router.post("/{gid}/resume")
async def resume_download(gid: str):
    """Resume a paused download"""
    success = await download_service.resume_download(gid)
    if success:
        return {"success": True, "message": "Download resumed"}
    raise HTTPException(status_code=400, detail="Failed to resume download")


@router.delete("/{gid}")
async def remove_download(gid: str):
    """Remove a download"""
    success = await download_service.remove_download(gid)
    if success:
        return {"success": True, "message": "Download removed"}
    raise HTTPException(status_code=400, detail="Failed to remove download")


@router.get("/files/list")
async def list_downloaded_files():
    """List all downloaded files"""
    files = file_manager.list_downloads()
    return {"files": files}


@router.get("/health/aria2")
async def check_aria2_health():
    """Check aria2 connection"""
    is_connected = await download_service.check_aria2_connection()
    return {
        "connected": is_connected,
        "message": "Aria2 is connected" if is_connected else "Aria2 is not accessible"
    }

