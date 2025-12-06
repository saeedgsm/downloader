"""
Configuration management using Singleton pattern
"""
import os
from pathlib import Path
from typing import Optional


class Config:
    """
    Singleton configuration class
    Manages all application settings
    """
    _instance: Optional['Config'] = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Config, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        
        # Base directories
        self.BASE_DIR = Path(__file__).parent.parent
        self.DOWNLOADS_DIR = self.BASE_DIR / "downloads"
        self.VIDEOS_DIR = self.BASE_DIR / "videos"
        self.STATIC_DIR = self.BASE_DIR / "static"
        
        # Create directories if they don't exist
        self.DOWNLOADS_DIR.mkdir(exist_ok=True)
        self.VIDEOS_DIR.mkdir(exist_ok=True)
        self.STATIC_DIR.mkdir(exist_ok=True)
        
        # Aria2 configuration
        self.ARIA2_HOST = os.getenv("ARIA2_HOST", "localhost")
        self.ARIA2_PORT = int(os.getenv("ARIA2_PORT", "6800"))
        self.ARIA2_SECRET = os.getenv("ARIA2_SECRET", "")
        self.ARIA2_RPC_URL = f"http://{self.ARIA2_HOST}:{self.ARIA2_PORT}/jsonrpc"
        
        # Server configuration
        self.HOST = os.getenv("HOST", "0.0.0.0")
        self.PORT = int(os.getenv("PORT", "80"))
        
        # Download settings
        self.MAX_CONCURRENT_DOWNLOADS = int(os.getenv("MAX_CONCURRENT_DOWNLOADS", "5"))
        self.MAX_DOWNLOAD_SPEED = os.getenv("MAX_DOWNLOAD_SPEED", "0")  # 0 = unlimited
        self.DEFAULT_CONNECTIONS = int(os.getenv("DEFAULT_CONNECTIONS", "16"))
        
        # Video streaming settings
        self.ALLOWED_VIDEO_EXTENSIONS = {'.mp4', '.mkv', '.avi', '.mov', '.webm', '.flv', '.m4v'}
        self.CHUNK_SIZE = 1024 * 1024  # 1MB chunks for streaming
        
        self._initialized = True
    
    @classmethod
    def get_instance(cls) -> 'Config':
        """Get singleton instance"""
        return cls()


config = Config.get_instance()

