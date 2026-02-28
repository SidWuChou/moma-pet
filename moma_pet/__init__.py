#!/usr/bin/env python3
"""
MomaPet - AI-Powered Pet Monitor
Main entry point
"""
import asyncio
import logging
import argparse
from datetime import datetime

from pet.camera import CameraManager
from pet.detector import PetDetector
from pet.analyzer import BehaviorAnalyzer
from pet.notifier import NotificationService
from pet.config import Config

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class MomaPet:
    """Main pet monitoring system"""
    
    def __init__(self, config_path: str = "config.yaml"):
        self.config = Config(config_path)
        self.camera = CameraManager(self.config)
        self.detector = PetDetector(self.config)
        self.analyzer = BehaviorAnalyzer(self.config)
        self.notifier = NotificationService(self.config)
        
    async def start_monitoring(self):
        """Start real-time pet monitoring"""
        logger.info("🐾 Starting MomaPet monitoring...")
        
        # Start camera
        await self.camera.start()
        
        # Main monitoring loop
        frame_count = 0
        while True:
            try:
                # Get frame
                frame = await self.camera.get_frame()
                if frame is None:
                    await asyncio.sleep(1)
                    continue
                    
                frame_count += 1
                
                # Detect pet every N frames (for performance)
                if frame_count % 10 == 0:
                    detection = await self.detector.detect(frame)
                    
                    if detection['has_pet']:
                        # Analyze behavior
                        behavior = await self.analyzer.analyze(detection)
                        
                        # Log behavior
                        self._log_behavior(behavior)
                        
                        # Send notification if significant
                        if behavior['alert']:
                            await self.notifier.send_alert(behavior)
                            
                # Log every minute
                if frame_count % 600 == 0:
                    summary = await self.analyzer.get_summary()
                    logger.info(f"📊 1-minute summary: {summary}")
                    
                await asyncio.sleep(0.1)
                
            except Exception as e:
                logger.error(f"Error in monitoring loop: {e}")
                await asyncio.sleep(5)
                
    def _log_behavior(self, behavior):
        """Log pet behavior"""
        pet_name = self.config.get('pet_name', 'Pet')
        activity = behavior.get('activity', 'unknown')
        emotion = behavior.get('emotion', 'neutral')
        
        logger.info(f"🐾 {pet_name}: {activity} ({emotion})")
        
    async def analyze_sound(self, audio_data):
        """Analyze pet sounds"""
        return await self.analyzer.analyze_sound(audio_data)
        
    async def get_daily_report(self):
        """Get daily activity report"""
        return await self.analyzer.get_daily_report()


async def main():
    parser = argparse.ArgumentParser(description="MomaPet - AI Pet Monitor")
    parser.add_argument('--config', default='config.yaml',
                       help='Config file path')
    parser.add_argument('--mode', choices=['monitor', 'sound', 'report'],
                       default='monitor', help='Operation mode')
    
    args = parser.parse_args()
    
    pet = MomaPet(args.config)
    
    if args.mode == 'monitor':
        await pet.start_monitoring()
    elif args.mode == 'sound':
        # Sound analysis mode
        logger.info("🎤 Sound analysis mode")
    elif args.mode == 'report':
        report = await pet.get_daily_report()
        print("\n" + "="*60)
        print("📊 DAILY PET REPORT")
        print("="*60)
        print(report)


if __name__ == "__main__":
    asyncio.run(main())
