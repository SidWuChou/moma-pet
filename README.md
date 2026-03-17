# 🐾 MomaPet - AI-Powered Pet Monitor

<div align="center">

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.10+-green.svg)
![Stars](https://img.shields.io/github/stars/SidWuChou/moma-pet?style=social)
![Forks](https://img.shields.io/github/forks/SidWuChou/moma-pet?style=social)

**🤖 AI-powered pet monitoring with real-time behavior analysis - 100% Free & Open Source!**

[📖 Features](#-features) · [🚀 Get Started](#-quick-start) · [🤝 Contribute](#-contributing) · [🏠 Home](#-home)

</div>

---

## ✨ Features

### 📹 Real-Time Monitoring
- **Live Camera Feed** - Watch your pet anywhere, anytime
- **Activity Detection** - Know what your pet is doing (sleeping, eating, playing)
- **Multi-Camera Support** - Monitor multiple pets at once

### 🧠 AI Behavior Analysis (Free!)
- **Emotion Recognition** - Understand your pet's mood
- **Need Detection** - Know when they want food, play, or go outside
- **Health Alerts** - Detect unusual behavior patterns
- **Sound Interpretation** - What does that bark/meow mean?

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

# Copy config
cp config.example.yaml config.yaml

# Edit config.yaml with your settings
vim config.yaml

# Run!
python moma_pet.py
```

### Configuration

```yaml
# config.yaml
camera:
  device: 0  # Camera index or URL
  
pet:
  type: dog  # dog, cat, rabbit, bird, hamster
  name: Buddy
  
notifications:
  telegram:
    enabled: true
    chat_id: YOUR_CHAT_ID
    bot_token: YOUR_BOT_TOKEN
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

## 🤝 Contributing

**100% Free & Open Source!**

This project is completely free to use. If you find it useful:

1. ⭐ **Star the repo** - Help us grow!
2. 🍴 **Fork it** - Make your own version
3. 📝 **Contribute** - PRs welcome!
4. 🐛 **Report bugs** - Help us improve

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

- [📖 Documentation](https://github.com/SidWuChou/moma-pet/wiki)
- [💬 Discord Community](https://discord.gg/momapet)
- [🐦 Twitter](https://twitter.com/moma_pet)
- [🐛 Report Issues](https://github.com/SidWuChou/moma-pet/issues)

---

## 📄 License

**MIT License** - 100% 开源免费！

永远免费，永费开源。无付费墙，无隐藏费用。

---

## 💝 支持 MomaPet

如果你喜欢 MomaPet，可以：

- ⭐ **Star 我们** - GitHub 上点个星
- 🍴 **Fork 并贡献** - 提交 Pull Request
- 💬 **参与讨论** - Issues 和 Discussions
- 💖 **赞助我们** - [GitHub Sponsors](https://github.com/sponsors/SidWuChou)
- 📢 **分享项目** - 告诉你的朋友

---

<div align="center">

**🐾 Made with ❤️ for pet lovers**

*Know what your pet is thinking*

**永远免费，永远开源**

**⭐ Star us on GitHub! ⭐**

</div>
