#!/usr/bin/env python3
"""
MomaPet - AI-Powered Pet Monitor
Now with REAL AI using MiniMax-M2.5
"""
import requests
import json
from datetime import datetime
import random

# MiniMax API
API_KEY = "sk-api-t3NvNNPlbsqIFLbqGrhlwMNTzUyPk2fqbGEg25SWSNSjgUPb9bl797i8tf53yqZfFAbwFxL9-89ioQ2U0vpWk_MR3gsDPXWHRBM_EaKCCmjEZL6GduxIn0k"

class MomaPetAI:
    def __init__(self, pet_name="Buddy", pet_type="dog"):
        self.pet_name = pet_name
        self.pet_type = pet_type
        self.activities = []
        
    def ask_ai(self, prompt):
        """Ask MiniMax AI"""
        url = "https://api.minimax.chat/v1/text/chatcompletion_v2"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {API_KEY}"
        }
        data = {
            "model": "MiniMax-M2.5",
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.7
        }
        r = requests.post(url, headers=headers, json=data, timeout=30)
        result = r.json()
        if 'choices' in result and result['choices']:
            return result['choices'][0]['message']['content']
        return "AI unavailable"
        
    def simulate_detection(self):
        """Simulate pet detection (in real version, this would be camera + ML)"""
        activities = {
            'dog': ['睡觉中', '正在吃饭', '在玩耍', '盯着窗外', '跑来跑去', '摇尾巴', '在喝水', '在门口等你'],
            'cat': ['睡觉中', '在梳理毛发', '盯着移动物体', '在窗台晒太阳', '在玩耍', '在吃饭', '喵喵叫', '在伸懒腰']
        }
        
        sounds = {
            'dog': ['汪汪叫', '呜呜声', '喘气声', '咖咖声', '打呼噜'],
            'cat': ['喵喵叫', '咕噜声', '嘶嘶声', '咪咪叫', '呼噜声']
        }
        
        pet_activities = activities.get(self.pet_type, activities['dog'])
        pet_sounds = sounds.get(self.pet_type, sounds['dog'])
        
        return {
            'activity': random.choice(pet_activities),
            'sound': random.choice(pet_sounds),
            'mood': random.choice(['开心', '平静', '警觉', '好奇', '慵懒']),
            'timestamp': datetime.now().isoformat()
        }
        
    def analyze_pet_state(self, detection):
        """Use AI to analyze pet's state and needs"""
        prompt = f"""你是一个专业的宠物行为分析师。请分析以下宠物状态:

- 宠物名字: {self.pet_name}
- 宠物类型: {self.pet_type}
- 当前活动: {detection['activity']}
- 发出的声音: {detection['sound']}
- 情绪状态: {detection['mood']}

请用中文给出:
1. 宠物现在可能在做什么 (1句话)
2. 宠物可能的情绪和需求
3. 给主人的建议 (如果有)

回答要简洁，控制在100字以内。"""
        
        return self.ask_ai(prompt)
        
    def generate_daily_report(self):
        """Generate daily activity report using AI"""
        prompt = f"""你是一个专业的宠物行为分析师。请为以下宠物生成一份每日报告:

- 宠物名字: {self.pet_name}
- 宠物类型: {self.pet_type}
- 今日活动记录: {', '.join(self.activities[-10:])}

请用中文给出:
1. 今日活动总结
2. 行为分析
3. 健康建议 (如果有)
4. 对主人的温情提示

回答要温馨、有爱，控制在200字以内。"""
        
        return self.ask_ai(prompt)
        
    def interpret_sound(self, sound):
        """Interpret what the pet's sound means"""
        prompt = f"""你是一个宠物语言专家。请解释以下宠物叫声的含义:

- 宠物类型: {self.pet_type}
- 发出的声音: {sound}

请用中文解释这个声音可能代表什么意思，宠物想要表达什么。回答要简洁，50字以内。"""
        
        return self.ask_ai(prompt)
        
    def run(self):
        """Run pet monitor"""
        print("\n" + "="*70)
        print("🐾 MOMAPET - AI-POWERED PET MONITOR")
        print("="*70)
        print(f"⏰ {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"🧠 Model: MiniMax-M2.5")
        print(f"🐕 Pet: {self.pet_name} ({self.pet_type})")
        print("="*70)
        
        # Simulate detection
        print("\n📷 检测宠物状态...")
        detection = self.simulate_detection()
        
        print(f"\n📍 当前状态:")
        print(f"   - 活动: {detection['activity']}")
        print(f"   - 声音: {detection['sound']}")
        print(f"   - 情绪: {detection['mood']}")
        
        # AI Analysis
        print("\n" + "="*70)
        print("🧠 AI 行为分析")
        print("="*70)
        
        analysis = self.analyze_pet_state(detection)
        print(analysis)
        
        # Store activity
        self.activities.append(detection['activity'])
        
        # Sound interpretation
        print("\n" + "="*70)
        print("🎵 叫声解读")
        print("="*70)
        
        sound_meaning = self.interpret_sound(detection['sound'])
        print(f"💬 {detection['sound']} 的含义: {sound_meaning}")
        
        print("\n" + "="*70)
        
        return detection


if __name__ == "__main__":
    # Example: Monitor a dog named "Buddy"
    pet = MomaPetAI(pet_name="豆豆", pet_type="dog")
    pet.run()
