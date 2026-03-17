# MomaPet 安装和使用指南

## 快速开始

### 方式 1: Docker (推荐)

```bash
# 1. 克隆项目
git clone https://github.com/SidWuChou/moma-pet.git
cd moma-pet

# 2. 复制配置文件
cp config.example.yaml config.yaml

# 3. 编辑配置文件
vim config.yaml

# 4. 启动 Docker
docker-compose up -d

# 5. 查看日志
docker-compose logs -f moma-pet
```

### 方式 2: 本地安装

```bash
# 1. 克隆项目
git clone https://github.com/SidWuChou/moma-pet.git
cd moma-pet

# 2. 创建虚拟环境
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows

# 3. 安装依赖
pip install -r requirements.txt

# 4. 复制配置文件
cp config.example.yaml config.yaml

# 5. 编辑配置文件
vim config.yaml

# 6. 运行程序
python moma_pet/__init__.py
```

## 配置说明

### 摄像头配置

```yaml
camera:
  device: 0  # 0 = 默认摄像头，或输入 IP 摄像头 URL
  resolution: 720p
  fps: 30
```

### AI 配置

```yaml
ai:
  provider: minimax
  api_key: YOUR_API_KEY_HERE
  model: MiniMax-M2.5
```

### 通知配置

#### Telegram 通知

```yaml
notifications:
  channels:
    telegram:
      enabled: true
      bot_token: YOUR_BOT_TOKEN
      chat_id: YOUR_CHAT_ID
```

#### Discord 通知

```yaml
notifications:
  channels:
    discord:
      enabled: true
      webhook_url: YOUR_WEBHOOK_URL
```

## 功能使用

### 1. 实时监控

程序启动后会自动：
- 读取摄像头画面
- 检测宠物活动
- 分析宠物情绪
- 解读宠物叫声

### 2. 获取 API Key

#### MiniMax API Key

1. 访问 https://www.minimaxi.com/
2. 注册账户
3. 创建 API Key
4. 复制到 config.yaml

#### Telegram Bot Token

1. 在 Telegram 中搜索 @BotFather
2. 发送 /newbot
3. 按照提示创建机器人
4. 复制 Token 到 config.yaml

### 3. 查看报告

```bash
# 查看最新报告
cat reports/daily_report_latest.txt

# 查看所有报告
ls -la reports/
```

## 故障排除

### 问题 1: 摄像头无法识别

```bash
# 检查摄像头设备
ls /dev/video*  # Linux
# 或在 Windows 中检查设备管理器
```

### 问题 2: API 连接失败

```bash
# 检查网络连接
ping api.minimax.chat

# 检查 API Key 是否正确
# 在 config.yaml 中验证 api_key
```

### 问题 3: 通知无法发送

```bash
# 检查 Telegram Bot Token
# 在 Telegram 中发送 /start 测试机器人

# 检查 Chat ID
# 在 Telegram 中发送任何消息，查看日志中的 Chat ID
```

## 开发

### 运行测试

```bash
pytest tests/ -v
```

### 代码格式化

```bash
black moma_pet/
```

### 代码检查

```bash
flake8 moma_pet/
```

## 贡献

欢迎提交 Issue 和 Pull Request！

## 许可证

MIT License
