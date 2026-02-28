# 🐾 MomaPet - AI-Powered Pet Monitor

<div align="center">

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.10+-green.svg)
![Stars](https://img.shields.io/github/stars/SidWuChou/moma-pet?style=social)

**AI-powered pet monitoring with real-time behavior analysis and smart notifications**

[📖 Features](#-features) · [🚀 Get Started](#-quick-start) · [💰 Pricing](#-pricing) · [🏠 Home](#-home)

</div>

---

## ✨ Features

### 📹 Real-Time Monitoring
- **Live Camera Feed** - Watch your pet anywhere, anytime
- **Activity Detection** - Know what your pet is doing (sleeping, eating, playing)
- **Sound Detection** - Detect barks, meows, and other sounds

### 🧠 AI Behavior Analysis
- **Emotion Recognition** - Understand your pet's mood
- **Need Detection** - Know when they want food, play, or go outside
- **Health Alerts** - Detect unusual behavior patterns

### 🔔 Smart Notifications
- **Real-Time Alerts** - Get notified immediately when something happens
- **Customizable Triggers** - Set your own notification rules
- **Multi-Channel** - Telegram, Discord, Email, Push

### 📊 Daily Reports
- **Activity Summary** - What did your pet do today?
- **Behavior Trends** - Track changes over time
- **Health Insights** - Early detection of potential issues

---

## 🏗️ How It Works

```
┌─────────────────────────────────────────────────────────┐
│                     MomaPet                             │
├─────────────────────────────────────────────────────────┤
│  ┌──────────┐  ┌──────────┐  ┌──────────┐            │
│  │  Camera  │─▶│    AI    │─▶│   Owner  │            │
│  │  Feed    │  │  Engine  │  │  Device  │            │
│  └──────────┘  └──────────┘  └──────────┘            │
│       │              │              │                   │
│       ▼              ▼              ▼                   │
│  ┌──────────────────────────────────────────┐          │
│  │         Behavior Analysis                  │          │
│  │  - Activity (sleep/eat/play)              │          │
│  │  - Sound (bark/meow/purr)                │          │
│  │  - Emotion (happy/anxious/alert)         │          │
│  └──────────────────────────────────────────┘          │
└─────────────────────────────────────────────────────────┘
```

---

## 🚀 Quick Start

### Installation

```bash
# Clone the repo
git clone https://github.com/SidWuChou/moma-pet.git
cd moma-pet

# Install dependencies
pip install -r requirements.txt

# Run
python moma_pet.py
```

### Configuration

```yaml
# config.yaml
camera:
  device: 0  # Camera index or URL
  fps: 30
  
pet:
  type: dog  # dog, cat
  name: Buddy
  
notifications:
  telegram:
    enabled: true
    chat_id: YOUR_CHAT_ID
    
ai:
  model: local  # local or cloud
  sensitivity: 0.7
```

---

## 📱 Use Cases

### 🐕 Dog Owners
- "Why is my dog barking?"
- "Is my dog getting enough exercise?"
- "Did my dog eat today?"

### 🐈 Cat Owners
- "What is my cat meowing about?"
- "Is my cat sleeping too much?"
- "When is my cat most active?"

### 🏠 Pet Sitters & Breeders
- Monitor multiple pets
- Track behavior over time
- Share updates with owners

---

## 💰 Pricing

| Feature | Free | Pro ($9.9/mo) | Enterprise ($49/mo) |
|---------|------|---------------|-------------------|
| Camera Feeds | 1 | 5 | Unlimited |
| AI Analysis | Basic | Advanced | Full |
| Notifications | Limited | Unlimited | Unlimited |
| Historical Data | 7 days | 30 days | Unlimited |
| Multi-user | ❌ | ✅ | ✅ |
| API Access | ❌ | ❌ | ✅ |

---

## 🤖 Supported Pets

- 🐕 Dogs (all breeds)
- 🐈 Cats
- 🐰 Rabbits
- 🦜 Birds
- 🐹 Hamsters
- More coming soon!

---

## 🔗 Links

- [Documentation](https://docs.moma-pet.dev)
- [Discord](https://discord.gg/momapet)
- [Twitter](https://twitter.com/moma_pet)
- [Report Issues](https://github.com/SidWuChou/moma-pet/issues)

---

<div align="center">

**🐾 Made with ❤️ for pet lovers**

*Know what your pet is thinking*

</div>
