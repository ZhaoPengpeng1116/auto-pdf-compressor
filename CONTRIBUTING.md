# 贡献指南

感谢您对 AutoPDF Compressor 项目的兴趣！我们欢迎任何形式的贡献，包括但不限于：

- 🐛 报告Bug
- 💡 提出新功能建议
- 📝 完善文档
- 💻 提交代码修复
- 🧪 添加测试用例

## 🤝 如何贡献

### 1. 报告问题

如果您发现了Bug或有功能建议，请先搜索 [Issues](https://github.com/ZhaoPengpeng1116/auto-pdf-compressor/issues) 确保没有重复。

报告问题时，请包含：

- 清晰的问题描述
- 复现步骤
- 环境信息（操作系统、Python版本）
- 相关的错误日志

### 2. 开发流程

```bash
# 1. Fork 项目
# 2. 克隆到本地
git clone https://github.com/ZhaoPengpeng1116/auto-pdf-compressor.git
cd auto-pdf-compressor

# 3. 创建功能分支
git checkout -b feature/your-feature-name

# 4. 进行开发
# ... 修改代码 ...

# 5. 运行测试
pytest

# 6. 提交更改
git add .
git commit -m "描述您的更改"

# 7. 推送到远程
git push origin feature/your-feature-name

# 8. 创建 Pull Request
```

### 3. 代码规范

本项目遵循以下规范：

- **Python**: [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- **格式化**: Black
- **类型提示**: 使用类型提示提高代码可读性
- **文档**: 所有公共函数需要包含 docstring

#### 安装开发工具

```bash
pip install black flake8 mypy pytest pytest-cov
```

#### 运行检查

```bash
# 代码格式化
black src/ tests/

# 代码检查
flake8 src/ tests/

# 类型检查
mypy src/

# 运行测试
pytest --cov=src tests/
```

### 4. 提交信息规范

提交信息请遵循 [Conventional Commits](https://www.conventionalcommits.org/) 格式：

```
<type>(<scope>): <description>

[可选的正文]

[可选的脚注]
```

类型 (type) 选项：

- `feat`: 新功能
- `fix`: Bug修复
- `docs`: 文档更新
- `style`: 代码格式（不影响功能）
- `refactor`: 代码重构
- `test`: 测试相关
- `chore`: 构建/工具相关

示例：

```
feat(core): 添加页面复杂度分析算法

- 新增边缘密度检测
- 添加内容类型识别
- 实现自适应压缩参数分配

Closes #123
```

### 5. Pull Request 指南

在创建 PR 时，请确保：

- [ ] 代码通过所有测试
- [ ] 代码已格式化 (black)
- [ ] 新功能包含相应的测试用例
- [ ] 文档已更新（如有必要）
- [ ] 提交信息清晰明了

PR 描述模板：

```markdown
## 描述
简明描述这个PR做了什么

## 更改类型
- [ ] Bug修复
- [ ] 新功能
- [ ] 破坏性更改
- [ ] 文档更新

## 测试
描述如何测试这些更改

## 截图（如适用）
添加截图帮助理解更改
```

## 🏗️ 项目架构

```
src/pdf_compressor/
├── core.py       # 核心压缩算法
├── cli.py        # 命令行接口
├── constants.py # 常量和枚举
└── utils.py     # 工具函数
```

### 核心模块说明

- **core.py**: 包含 `PDFCompressor` 类，负责页面分析、压缩参数分配和实际压缩
- **cli.py**: 使用 Click 框架实现的命令行工具
- **constants.py**: 定义压缩级别、内容类型等枚举
- **utils.py**: 辅助函数

## ❓ 问题解答

**Q: 我可以提出哪些类型的贡献？**

A: 任何帮助改进项目的方式都欢迎！不仅仅是代码，也可以是文档、翻译、测试等。

**Q: 如何开始开发？**

A: 可以从标记为 `good first issue` 的问题开始，这些问题通常比较简单，适合新手。

**Q: 我的PR没有被接受怎么办？**

A: 不要灰心！请仔细阅读反馈，进行修改后再次提交。我们的团队会尽力提供帮助。

## 📬 联系

- 问题反馈：https://github.com/ZhaoPengpeng1116/auto-pdf-compressor/issues
- 功能建议：https://github.com/ZhaoPengpeng1116/auto-pdf-compressor/discussions

---

感谢您的贡献！🎉
