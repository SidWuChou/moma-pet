"""Behavior Analyzer - AI analysis of pet behavior"""
import asyncio
import logging
from datetime import datetime, timedelta
from typing import Dict, List
from collections import defaultdict, deque

logger = logging.getLogger(__name__)


class BehaviorAnalyzer:
    """Analyzes pet behavior and generates insights"""
    
    def __init__(self, config):
        self.config = config
        self.pet_name = config.get('pet_name', 'Pet')
        self.pet_type = config.get('pet_type', 'dog')
        
        # Activity tracking
        self.activities = deque(maxlen=1000)
        self.sounds = deque(maxlen=500)
        self.emotions = deque(maxlen=500)
        
        # Activity patterns
        self.activity_counts = defaultdict(int)
        self.sound_counts = defaultdict(int)
        
        # Alert thresholds
        self.alert_threshold = config.get('alert_threshold', 0.7)
        
    async def analyze(self, detection: Dict) -> Dict:
        """Analyze pet behavior from detection"""
        if not detection.get('has_pet'):
            return {'has_pet': False}
            
        # Analyze based on pet type
        activity = self._classify_activity(detection)
        emotion = self._classify_emotion(detection)
        need = self._detect_need(activity, emotion)
        
        # Log activity
        behavior = {
            'timestamp': datetime.now().isoformat(),
            'activity': activity,
            'emotion': emotion,
            'need': need,
            'alert': need != 'none',
            'confidence': detection.get('confidence', 0.8)
        }
        
        # Store for analysis
        self.activities.append(behavior)
        self.activity_counts[activity] += 1
        self.emotions.append(emotion)
        
        return behavior
        
    def _classify_activity(self, detection: Dict) -> str:
        """Classify what the pet is doing"""
        # In production, analyze frame sequence for motion patterns
        activities = ['sleeping', 'eating', 'playing', 'walking', 'sitting', 'standing']
        
        # Simulated classification
        import random
        return random.choice(activities)
        
    def _classify_emotion(self, detection: Dict) -> str:
        """Classify pet's emotion"""
        emotions = ['happy', 'calm', 'alert', 'anxious', 'excited']
        
        import random
        return random.choice(emotions)
        
    def _detect_need(self, activity: str, emotion: str) -> str:
        """Detect what the pet needs"""
        needs = []
        
        # Activity-based needs
        if activity == 'eating':
            needs.append('food')
        elif activity == 'playing':
            needs.append('play')
            
        # Emotion-based needs
        if emotion == 'anxious':
            needs.append('comfort')
        elif emotion == 'alert':
            needs.append('attention')
            
        # Default
        if not needs:
            return 'none'
            
        return needs[0]  # Return primary need
        
    async def analyze_sound(self, audio_data) -> Dict:
        """Analyze pet sounds"""
        # In production, use audio ML model
        # For now, simulate
        
        sound_types = {
            'dog': ['bark', 'whimper', 'growl', 'howl', 'snore'],
            'cat': ['meow', 'purr', 'hiss', 'chirp', 'yowl'],
            'bird': ['chirp', 'sing', 'squawk', 'talk']
        }
        
        import random
        pet_sounds = sound_types.get(self.pet_type, sound_types['dog'])
        sound = random.choice(pet_sounds)
        
        meaning = self._interpret_sound(sound)
        
        result = {
            'sound': sound,
            'meaning': meaning,
            'urgency': random.choice(['low', 'medium', 'high'])
        }
        
        self.sounds.append(result)
        self.sound_counts[sound] += 1
        
        return result
        
    def _interpret_sound(self, sound: str) -> str:
        """Interpret what the sound means"""
        interpretations = {
            # Dog sounds
            'bark': 'Alert - someone at door or wants attention',
            'whimper': 'Needs something - food, water, or to go out',
            'growl': 'Warning - back off',
            'howl': 'Communication - lonely or responding to sound',
            'snore': 'Sleeping - all good!',
            # Cat sounds
            'meow': 'Communication - various needs',
            'purr': 'Content - happy and relaxed',
            'hiss': 'Fear or anger - give space',
            'chirp': 'Interest - saw prey (real or toy)',
            'yowl': 'Distress or mating - check on them',
            # Bird sounds
            'chirp': 'Content - normal chatter',
            'sing': 'Happy - entertainment',
            'squawk': 'Alert - something caught attention',
            'talk': 'Social - wants interaction'
        }
        return interpretations.get(sound, 'Unknown sound')
        
    async def get_summary(self) -> Dict:
        """Get activity summary"""
        if not self.activities:
            return {'message': 'No activity data yet'}
            
        # Calculate most common
        activity_set = list(self.activity_counts.items())
        activity_set.sort(key=lambda x: x[1], reverse=True)
        
        return {
            'total_activities': len(self.activities),
            'most_common_activity': activity_set[0][0] if activity_set else 'unknown',
            'recent_emotions': list(self.emotions)[-5:]
        }
        
    async def get_daily_report(self) -> str:
        """Generate daily report"""
        summary = await self.get_summary()
        
        report = f"""
🐾 Daily Report for {self.pet_name}
📅 Date: {datetime.now().strftime('%Y-%m-%d')}

📊 Activity Summary:
- Total Activities: {summary.get('total_activities', 0)}
- Most Active: {summary.get('most_common_activity', 'N/A')}

🎵 Sound Analysis:
- Total Sounds: {len(self.sounds)}
- Sound Types: {dict(self.sound_counts)}

💡 Insights:
- Your pet seems to be doing well!
- Check the app for detailed behavior patterns

---
Generated by MomaPet 🐾
"""
        return report
