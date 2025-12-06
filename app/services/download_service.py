"""
Download service using Strategy pattern
Supports multiple download backends (aria2, wget, etc.)
"""
import json
import httpx
import asyncio
from pathlib import Path
from typing import Optional, List, Dict
from datetime import datetime
from app.config import Config
from app.models.download import DownloadInfo, DownloadStatus, DownloadRequest
from app.utils.file_manager import FileManager


class DownloadService:
    """
    Download service using Strategy pattern
    Implements Interface Segregation Principle
    """
    
    def __init__(self):
        self.config = Config.get_instance()
        self.file_manager = FileManager()
        self._active_downloads: Dict[str, DownloadInfo] = {}
    
    async def _aria2_rpc_call(self, method: str, params: List) -> Dict:
        """Make RPC call to aria2"""
        try:
            payload = {
                "jsonrpc": "2.0",
                "id": "qwer",
                "method": method,
                "params": params
            }
            
            if self.config.ARIA2_SECRET:
                payload["params"] = [f"token:{self.config.ARIA2_SECRET}"] + params
            
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.post(
                    self.config.ARIA2_RPC_URL,
                    json=payload
                )
                response.raise_for_status()
                result = response.json()
                
                if "error" in result:
                    raise Exception(f"Aria2 RPC Error: {result['error']}")
                
                return result.get("result", {})
        except Exception as e:
            raise Exception(f"Failed to connect to aria2: {str(e)}")
    
    async def add_download(self, request: DownloadRequest) -> DownloadInfo:
        """Add a new download task"""
        try:
            # Prepare options
            options = {
                "dir": str(self.config.DOWNLOADS_DIR),
                "max-connection-per-server": str(request.max_connections or self.config.DEFAULT_CONNECTIONS),
            }
            
            if request.max_speed:
                options["max-overall-download-limit"] = request.max_speed
            
            if request.filename:
                options["out"] = request.filename
            
            # Add download
            params = [[request.url], options]
            result = await self._aria2_rpc_call("aria2.addUri", params)
            gid = result
            
            # Get download info
            download_info = await self.get_download_info(gid)
            self._active_downloads[gid] = download_info
            
            return download_info
        except Exception as e:
            raise Exception(f"Failed to add download: {str(e)}")
    
    async def get_download_info(self, gid: str) -> DownloadInfo:
        """Get download information by GID"""
        try:
            result = await self._aria2_rpc_call("aria2.tellStatus", [gid])
            
            status_map = {
                "active": DownloadStatus.ACTIVE,
                "waiting": DownloadStatus.PENDING,
                "paused": DownloadStatus.PAUSED,
                "complete": DownloadStatus.COMPLETE,
                "error": DownloadStatus.ERROR,
                "removed": DownloadStatus.REMOVED
            }
            
            status = status_map.get(result.get("status", "error"), DownloadStatus.ERROR)
            
            files = result.get("files", [])
            filename = None
            if files and len(files) > 0:
                path = files[0].get("path", "")
                if path:
                    filename = Path(path).name
            
            download_info = DownloadInfo(
                gid=gid,
                url=result.get("files", [{}])[0].get("uris", [{}])[0].get("uri", ""),
                filename=filename,
                status=status,
                total_length=int(result.get("totalLength", 0)),
                completed_length=int(result.get("completedLength", 0)),
                download_speed=int(result.get("downloadSpeed", 0)),
                upload_speed=int(result.get("uploadSpeed", 0)),
                connections=int(result.get("connections", 0)),
                error_message=result.get("errorMessage"),
                created_at=datetime.now(),
                completed_at=datetime.fromtimestamp(int(result.get("completedTime", 0)) / 1000000) if result.get("completedTime") else None
            )
            
            return download_info
        except Exception as e:
            raise Exception(f"Failed to get download info: {str(e)}")
    
    async def get_all_downloads(self) -> List[DownloadInfo]:
        """Get all active downloads"""
        try:
            # Get active downloads
            active_result = await self._aria2_rpc_call("aria2.tellActive", [])
            # Get waiting downloads
            waiting_result = await self._aria2_rpc_call("aria2.tellWaiting", [0, 100])
            # Get stopped downloads
            stopped_result = await self._aria2_rpc_call("aria2.tellStopped", [0, 100])
            
            all_gids = []
            for item in active_result + waiting_result + stopped_result:
                gid = item.get("gid")
                if gid:
                    all_gids.append(gid)
            
            downloads = []
            for gid in all_gids:
                try:
                    download_info = await self.get_download_info(gid)
                    downloads.append(download_info)
                except:
                    continue
            
            return downloads
        except Exception as e:
            raise Exception(f"Failed to get downloads: {str(e)}")
    
    async def pause_download(self, gid: str) -> bool:
        """Pause a download"""
        try:
            await self._aria2_rpc_call("aria2.pause", [gid])
            return True
        except:
            return False
    
    async def resume_download(self, gid: str) -> bool:
        """Resume a paused download"""
        try:
            await self._aria2_rpc_call("aria2.unpause", [gid])
            return True
        except:
            return False
    
    async def remove_download(self, gid: str) -> bool:
        """Remove a download"""
        try:
            await self._aria2_rpc_call("aria2.remove", [gid])
            if gid in self._active_downloads:
                del self._active_downloads[gid]
            return True
        except:
            return False
    
    async def check_aria2_connection(self) -> bool:
        """Check if aria2 is accessible"""
        try:
            await self._aria2_rpc_call("aria2.getVersion", [])
            return True
        except:
            return False

