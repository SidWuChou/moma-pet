"""Notification Service - Send alerts to pet owners"""
import asyncio
import logging
import aiohttp
from typing import Dict

logger = logging.getLogger(__name__)


class NotificationService:
    """Sends notifications to pet owners"""
    
    def __init__(self, config):
        self.config = config
        
        # Telegram
        self.telegram_enabled = config.get('telegram_enabled', False)
        self.telegram_token = config.get('telegram_token', '')
        self.telegram_chat_id = config.get('telegram_chat_id', '')
        
        # Discord
        self.discord_enabled = config.get('discord_enabled', False)
        self.discord_webhook = config.get('discord_webhook', '')
        
        # Email
        self.email_enabled = config.get('email_enabled', False)
        
    async def send_alert(self, behavior: Dict):
        """Send alert about pet behavior"""
        message = self._format_alert(behavior)
        
        if self.telegram_enabled:
            await self._send_telegram(message)
            
        if self.discord_enabled:
            await self._send_discord(message)
            
        if self.email_enabled:
            await self._send_email(message)
            
        logger.info(f"🔔 Alert sent: {behavior.get('need', 'none')}")
            
    def _format_alert(self, behavior: Dict) -> str:
        """Format behavior as alert message"""
        pet_name = self.config.get('pet_name', 'Pet')
        activity = behavior.get('activity', 'doing something')
        emotion = behavior.get('emotion', 'neutral')
        need = behavior.get('need', 'nothing specific')
        
        emoji = self._get_emoji(need)
        
        message = f"""
{emoji} *{pet_name} Alert*

📍 Activity: {activity}
😊 Emotion: {emotion}
💡 Needs: {need}

⏰ Time: {behavior.get('timestamp', 'now')}
"""
        return message
        
    def _get_emoji(self, need: str) -> str:
        """Get emoji for need type"""
        emojis = {
            'food': '🍖',
            'water': '💧',
            'play': '🎾',
            'attention': '👋',
            'comfort': '🤗',
            'outdoor': '🚪',
            'none': '✅'
        }
        return emojis.get(need, '🐾')
        
    async def _send_telegram(self, message: str):
        """Send via Telegram"""
        if not self.telegram_token or not self.telegram_chat_id:
            return
            
        url = f"https://api.telegram.org/bot{self.telegram_token}/sendMessage"
        data = {
            'chat_id': self.telegram_chat_id,
            'text': message,
            'parse_mode': 'Markdown'
        }
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(url, json=data) as resp:
                    if resp.status != 200:
                        logger.error(f"Telegram error: {resp.status}")
        except Exception as e:
            logger.error(f"Failed to send Telegram: {e}")
            
    async def _send_discord(self, message: str):
        """Send via Discord webhook"""
        if not self.discord_webhook:
            return
            
        data = {
            'content': message,
            'username': 'MomaPet'
        }
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(self.discord_webhook, json=data) as resp:
                    if resp.status != 204:
                        logger.error(f"Discord error: {resp.status}")
        except Exception as e:
            logger.error(f"Failed to send Discord: {e}")
            
    async def _send_email(self, message: str):
        """Send via email (placeholder)"""
        # Implement email sending
        pass
