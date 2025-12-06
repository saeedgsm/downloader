"""
Video streaming service
Handles video file streaming with range requests support
"""
from pathlib import Path
from typing import Optional, Tuple
from fastapi import HTTPException
from fastapi.responses import StreamingResponse
import os
from app.config import Config
from app.utils.file_manager import FileManager


class StreamService:
    """
    Video streaming service
    Follows Single Responsibility Principle
    """
    
    def __init__(self):
        self.config = Config.get_instance()
        self.file_manager = FileManager()
    
    def get_video_stream(self, filename: str, range_header: Optional[str] = None) -> Tuple[StreamingResponse, int, int, int]:
        """
        Get video stream with range request support
        Returns: (StreamingResponse, start, end, file_size)
        """
        video_path = self.file_manager.get_video_path(filename)
        
        if not self.file_manager.file_exists(video_path):
            raise HTTPException(status_code=404, detail="Video file not found")
        
        file_size = self.file_manager.get_file_size(video_path)
        if file_size is None:
            raise HTTPException(status_code=500, detail="Could not determine file size")
        
        # Parse range header
        start = 0
        end = file_size - 1
        
        if range_header:
            range_match = range_header.replace('bytes=', '').split('-')
            if range_match[0]:
                start = int(range_match[0])
            if len(range_match) > 1 and range_match[1]:
                end = int(range_match[1])
        
        chunk_size = min(self.config.CHUNK_SIZE, end - start + 1)
        
        def generate():
            with open(video_path, 'rb') as video_file:
                video_file.seek(start)
                remaining = end - start + 1
                
                while remaining:
                    chunk_size_to_read = min(chunk_size, remaining)
                    chunk = video_file.read(chunk_size_to_read)
                    if not chunk:
                        break
                    remaining -= len(chunk)
                    yield chunk
        
        content_length = end - start + 1
        headers = {
            'Content-Range': f'bytes {start}-{end}/{file_size}',
            'Accept-Ranges': 'bytes',
            'Content-Length': str(content_length),
            'Content-Type': self._get_content_type(video_path.suffix),
        }
        
        status_code = 206 if range_header else 200
        
        response = StreamingResponse(
            generate(),
            status_code=status_code,
            headers=headers,
            media_type=self._get_content_type(video_path.suffix)
        )
        
        return response, start, end, file_size
    
    def _get_content_type(self, extension: str) -> str:
        """Get MIME type for video extension"""
        content_types = {
            '.mp4': 'video/mp4',
            '.mkv': 'video/x-matroska',
            '.avi': 'video/x-msvideo',
            '.mov': 'video/quicktime',
            '.webm': 'video/webm',
            '.flv': 'video/x-flv',
            '.m4v': 'video/x-m4v',
        }
        return content_types.get(extension.lower(), 'video/mp4')
    
    def get_video_info(self, filename: str) -> dict:
        """Get video file information"""
        video_path = self.file_manager.get_video_path(filename)
        
        if not self.file_manager.file_exists(video_path):
            raise HTTPException(status_code=404, detail="Video file not found")
        
        file_size = self.file_manager.get_file_size(video_path)
        
        return {
            "filename": filename,
            "size": file_size,
            "content_type": self._get_content_type(video_path.suffix),
            "path": str(video_path)
        }

