"""
Video streaming API router
"""
from fastapi import APIRouter, HTTPException, Request, Response
from typing import List
from app.services.stream_service import StreamService
from app.utils.file_manager import FileManager

router = APIRouter(prefix="/api/stream", tags=["Streaming"])

stream_service = StreamService()
file_manager = FileManager()


@router.get("/videos")
async def list_videos():
    """List all available videos"""
    videos = file_manager.list_videos()
    return {"videos": videos}


@router.get("/video/{filename}")
async def stream_video(filename: str, request: Request):
    """Stream video file with range request support"""
    try:
        range_header = request.headers.get("range")
        response, start, end, file_size = stream_service.get_video_stream(filename, range_header)
        return response
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/video/{filename}/info")
async def get_video_info(filename: str):
    """Get video file information"""
    try:
        info = stream_service.get_video_info(filename)
        return info
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

