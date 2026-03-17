# 贡献指南

感谢你对 MomaPet 的兴趣！我们欢迎所有形式的贡献。

## 如何贡献

### 1. 报告 Bug

如果你发现了 bug，请：

1. 检查 [Issues](https://github.com/SidWuChou/moma-pet/issues) 是否已有相同报告
2. 创建新 Issue，包含：
   - 清晰的标题
   - 详细的描述
   - 复现步骤
   - 预期行为 vs 实际行为
   - 系统信息（OS、Python 版本等）

### 2. 提交功能建议

有好的想法？请：

1. 创建 Issue 描述你的想法
2. 解释为什么这个功能有用
3. 讨论可能的实现方式

### 3. 提交代码

#### 准备工作

```bash
# Fork 项目
# Clone 你的 fork
git clone https://github.com/YOUR_USERNAME/moma-pet.git
cd moma-pet

# 创建新分支
git checkout -b feature/your-feature-name

# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
pip install pytest black flake8
```

#### 开发

```bash
# 编写代码
# 遵循 PEP 8 风格

# 运行测试
pytest tests/ -v

# 代码格式化
black moma_pet/

# 代码检查
flake8 moma_pet/
```

#### 提交 PR

1. Commit 你的改动：
   ```bash
   git commit -m "Add feature: description"
   ```

2. Push 到你的 fork：
   ```bash
   git push origin feature/your-feature-name
   ```

3. 创建 Pull Request：
   - 清晰的标题
   - 详细的描述
   - 关联相关 Issue
   - 包含测试用例

## 代码风格

- 遵循 PEP 8
- 使用 Black 格式化
- 添加类型提示
- 编写文档字符串

## 提交信息规范

```
<type>: <subject>

<body>

<footer>
```

类型：
- `feat`: 新功能
- `fix`: Bug 修复
- `docs`: 文档
- `style`: 代码风格
- `refactor`: 重构
- `test`: 测试
- `chore`: 构建/依赖

例子：
```
feat: Add emotion recognition for cats

- Implement emotion detection using MiniMax API
- Add cat-specific emotion patterns
- Update tests

Closes #123
```

## 开发流程

1. Fork 项目
2. 创建特性分支
3. 编写代码和测试
4. 确保所有测试通过
5. 提交 PR
6. 等待审查
7. 根据反馈修改
8. 合并！

## 社区指南

- 尊重所有贡献者
- 建设性的反馈
- 不要骚扰或歧视任何人
- 遵守 [行为准则](CODE_OF_CONDUCT.md)

## 问题？

- 📖 查看 [文档](README.md)
- 💬 在 [Discussions](https://github.com/SidWuChou/moma-pet/discussions) 提问
- 📧 联系维护者

感谢你的贡献！🐾
