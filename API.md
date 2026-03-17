# MomaPet API 文档

## 概述

MomaPet 提供 RESTful API 用于集成和扩展功能。

## 基础信息

- **基础 URL**: `http://localhost:8000/api`
- **认证**: 暂无（开发版本）
- **响应格式**: JSON

## 端点

### 1. 获取当前宠物状态

**请求**
```
GET /api/pet/status
```

**响应**
```json
{
  "pet_name": "豆豆",
  "pet_type": "dog",
  "current_activity": "睡觉中",
  "current_sound": "打呼噜",
  "mood": "平静",
  "timestamp": "2026-03-17T11:47:00Z"
}
```

### 2. 获取今日活动记录

**请求**
```
GET /api/pet/activities?date=2026-03-17
```

**响应**
```json
{
  "date": "2026-03-17",
  "activities": [
    "睡觉中",
    "正在吃饭",
    "在玩耍",
    "盯着窗外"
  ],
  "total_count": 4
}
```

### 3. 获取每日报告

**请求**
```
GET /api/reports/daily?date=2026-03-17
```

**响应**
```json
{
  "date": "2026-03-17",
  "report": "今天豆豆表现很好...",
  "generated_at": "2026-03-17T20:00:00Z"
}
```

### 4. 获取行为分析

**请求**
```
POST /api/analyze
Content-Type: application/json

{
  "activity": "睡觉中",
  "sound": "打呼噜",
  "mood": "平静"
}
```

**响应**
```json
{
  "analysis": "豆豆现在睡得很香...",
  "recommendations": "让它继续休息"
}
```

### 5. 获取叫声解读

**请求**
```
POST /api/interpret-sound
Content-Type: application/json

{
  "sound": "汪汪叫",
  "pet_type": "dog"
}
```

**响应**
```json
{
  "sound": "汪汪叫",
  "meaning": "豆豆可能想要出去散步或者需要注意"
}
```

## 错误处理

所有错误响应都遵循以下格式：

```json
{
  "error": "错误代码",
  "message": "错误描述",
  "timestamp": "2026-03-17T11:47:00Z"
}
```

### 常见错误码

- `400`: 请求参数错误
- `401`: 未授权
- `404`: 资源不存在
- `500`: 服务器错误

## 示例

### Python

```python
import requests

# 获取宠物状态
response = requests.get('http://localhost:8000/api/pet/status')
data = response.json()
print(f"宠物: {data['pet_name']}")
print(f"活动: {data['current_activity']}")
```

### JavaScript

```javascript
// 获取宠物状态
fetch('http://localhost:8000/api/pet/status')
  .then(response => response.json())
  .then(data => {
    console.log(`宠物: ${data.pet_name}`);
    console.log(`活动: ${data.current_activity}`);
  });
```

### cURL

```bash
# 获取宠物状态
curl http://localhost:8000/api/pet/status

# 分析宠物行为
curl -X POST http://localhost:8000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "activity": "睡觉中",
    "sound": "打呼噜",
    "mood": "平静"
  }'
```

## 速率限制

暂无速率限制（开发版本）

## 版本历史

- v1.0.0 (2026-03-17): 初始版本
