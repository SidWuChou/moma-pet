"""Configuration Module"""
import yaml
from typing import Any


class Config:
    """Configuration manager for MomaPet"""
    
    def __init__(self, config_path: str = "config.yaml"):
        self.config_path = config_path
        self._config = {}
        self._load()
        
    def _load(self):
        """Load config from file"""
        try:
            with open(self.config_path, 'r') as f:
                self._config = yaml.safe_load(f) or {}
        except FileNotFoundError:
            self._config = self._default()
            
    def _default(self) -> dict:
        """Default configuration"""
        return {
            # Camera
            'camera_device': 0,
            'camera_fps': 30,
            
            # Pet
            'pet_type': 'dog',
            'pet_name': 'Buddy',
            
            # Detection
            'detection_threshold': 0.5,
            
            # Alerts
            'alert_threshold': 0.7,
            'telegram_enabled': False,
            'telegram_token': '',
            'telegram_chat_id': '',
            'discord_enabled': False,
            'discord_webhook': '',
            'email_enabled': False,
            
            # AI
            'ai_model': 'local',
            'sensitivity': 0.7
        }
        
    def get(self, key: str, default: Any = None) -> Any:
        """Get config value"""
        return self._config.get(key, default)
        
    def set(self, key: str, value: Any):
        """Set config value"""
        self._config[key] = value
