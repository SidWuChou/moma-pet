"""Camera Manager Module"""
import asyncio
import logging
from typing import Optional
import cv2

logger = logging.getLogger(__name__)


class CameraManager:
    """Manages camera input for pet monitoring"""
    
    def __init__(self, config):
        self.config = config
        self.camera_device = config.get('camera_device', 0)
        self.fps = config.get('camera_fps', 30)
        self._cap = None
        self._running = False
        
    async def start(self):
        """Start camera"""
        logger.info(f"📷 Starting camera {self.camera_device}")
        self._cap = cv2.VideoCapture(self.camera_device)
        self._cap.set(cv2.CAP_PROP_FPS, self.fps)
        self._running = True
        
        if not self._cap.isOpened():
            logger.error("Failed to open camera")
            return False
            
        logger.info("📷 Camera started successfully")
        return True
        
    async def get_frame(self):
        """Get current frame"""
        if not self._cap or not self._running:
            return None
            
        ret, frame = self._cap.read()
        if ret:
            return frame
        return None
        
    async def stop(self):
        """Stop camera"""
        self._running = False
        if self._cap:
            self._cap.release()
            
    def is_running(self):
        """Check if camera is running"""
        return self._running and self._cap and self._cap.isOpened()
