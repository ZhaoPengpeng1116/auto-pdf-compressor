# AutoPDF Compressor

[![PyPI Version](https://img.shields.io/pypi/v/auto-pdf-compressor.svg)](https://pypi.org/project/auto-pdf-compressor/)
[![Python Versions](https://img.shields.io/pypi/pyversions/auto-pdf-compressor.svg)](https://pypi.org/project/auto-pdf-compressor/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Build Status](https://img.shields.io/github/actions/workflow/status/ZhaoPengpeng1116/auto-pdf-compressor/test.yml)](https://github.com/ZhaoPengpeng1116/auto-pdf-compressor/actions)

> 📄 基于**内容感知**的智能PDF压缩工具，在文件大小和视觉质量之间取得最佳平衡。

## ✨ 特性

- 🧠 **智能页面分析** - 自动识别页面内容类型（纯文本/图文混排/图片密集）
- 📊 **自适应压缩** - 根据每页复杂度动态分配压缩质量
- ⚡ **高效压缩** - 支持压缩率高达15-20倍
- 🔄 **批量处理** - 支持文件夹批量压缩
- 🎯 **精确控制** - 支持自定义目标文件大小和压缩级别

## 📊 压缩效果

| 原始文件 | 压缩后 | 压缩率 | 节省空间 |
|---------|--------|--------|----------|
| 33.39 MB | 1.74 MB | 19.2x | 94.8% |
| 15.20 MB | 2.10 MB | 7.2x | 86.2% |
| 8.50 MB | 1.20 MB | 7.1x | 85.9% |

## 🚀 快速开始

### 安装

```bash
pip install auto-pdf-compressor
```

### 命令行使用

```bash
# 基本使用
pdf-compress input.pdf output.pdf

# 指定目标大小 (MB)
pdf-compress input.pdf output.pdf -s 3

# 指定压缩级别 (high/medium/low)
pdf-compress input.pdf output.pdf -l high

# 显示详细日志
pdf-compress input.pdf output.pdf -v

# 显示页面分析报告
pdf-compress input.pdf output.pdf --report

# 批量处理
pdf-compress batch ./pdfs ./compressed -r
```

### 代码中使用

```python
from pdf_compressor import PDFCompressor, CompressionLevel

# 创建压缩器
compressor = PDFCompressor(verbose=True)

# 执行压缩
result = compressor.compress(
    input_path="input.pdf",
    output_path="output.pdf",
    target_size_mb=2.0,        # 目标大小
    compression_level=CompressionLevel.MEDIUM
)

# 查看结果
print(f"压缩率: {result.compression_ratio:.1f}倍")
print(f"原始大小: {result.input_size / 1024 / 1024:.2f} MB")
print(f"压缩后: {result.output_size / 1024 / 1024:.2f} MB")
```

## 📖 使用指南

### 压缩级别

| 级别 | 描述 | 适用场景 |
|------|------|----------|
| `high` | 最高质量 (300 DPI) | 印刷、存档 |
| `medium` | 均衡质量 (150 DPI) | 电子书、文档分享 |
| `low` | 最小体积 (72 DPI) | 屏幕查看、邮件附件 |

### 工作原理

1. **页面分析** - 对每页进行多维度检测：
   - 内容类型识别（文本/图片/混合）
   - 复杂度评估（图片数量、边缘密度、色彩丰富度）
   - 扫描件识别

2. **智能分配** - 根据分析结果分配压缩参数：
   - 高复杂度页面 → 高质量压缩
   - 低复杂度页面 → 较低质量压缩

3. **自适应优化** - 迭代压缩直到满足目标大小

### 高级用法

```python
# 获取页面分析报告
compressor = PDFCompressor()
result = compressor.compress("input.pdf", "output.pdf")
print(compressor.get_page_report())

# 批量处理
import os
for f in os.listdir("./pdfs"):
    if f.endswith(".pdf"):
        result = compressor.compress(f"./pdfs/{f}", f"./output/{f}")
```

## 📦 项目结构

```
auto-pdf-compressor/
├── src/
│   └── pdf_compressor/       # 主包
│       ├── __init__.py       # 包入口
│       ├── core.py           # 核心算法
│       ├── cli.py           # 命令行工具
│       ├── constants.py     # 常量定义
│       └── utils.py         # 工具函数
├── tests/                   # 测试目录
├── docs/                    # 文档
├── samples/                 # 示例文件
├── README.md               # 说明文档
├── CHANGELOG.md            # 更新日志
├── CONTRIBUTING.md         # 贡献指南
├── LICENSE                 # MIT许可证
└── pyproject.toml          # 项目配置
```

## 🛠️ 开发

### 环境配置

```bash
# 克隆项目
git clone https://github.com/ZhaoPengpeng1116/auto-pdf-compressor.git
cd auto-pdf-compressor

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows

# 安装依赖
pip install -e .
pip install -r requirements-dev.txt

# 运行测试
pytest

# 运行示例
python examples/compress_example.py
```

### 依赖

- `pymupdf` - PDF处理
- `Pillow` - 图片处理
- `numpy` - 数值计算
- `click` - CLI框架

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 了解贡献指南。

## 📝 许可证

MIT License - 查看 [LICENSE](LICENSE) 了解详情。

## 🙏 感谢

- [PyMuPDF](https://pymupdf.readthedocs.io/) - 强大的PDF处理库
- [Pillow](https://python-pillow.org/) - Python图像处理

---

<p align="center">
  用 ❤️ 制作 by AutoPDF Team
</p>
