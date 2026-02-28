# 更新日志

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-02-26

### Added

- 🎉 **初始版本发布**
- 智能PDF压缩核心算法
- 页面多维度分析功能
  - 内容类型识别 (文本/图片/混合/扫描件)
  - 复杂度评估 (边缘密度、色彩丰富度)
  - 图像数量和面积统计
- 自适应压缩参数分配
- 迭代优化直到达到目标大小
- 命令行工具 (CLI)
  - 单文件压缩命令
  - 批量处理命令
  - 多种压缩级别支持 (high/medium/low)
  - 页面分析报告生成
- 完整的项目结构
  - 模块化代码设计
  - 单元测试框架
  - 详细的文档

### Features

- 支持目标大小指定 (默认2MB)
- 支持自定义压缩级别
- 批量处理文件夹
- 详细的压缩日志输出
- 页面分析报告

### Compression Levels

| Level | DPI | Description |
|-------|-----|-------------|
| high | 300 | 最高质量 (Pre-press) |
| medium | 150 | 均衡质量 (E-book) |
| low | 72 | 最小体积 (Screen) |

### Performance

- 压缩率: 最高可达 15-20倍
- 支持大文件处理 (测试到33MB+)
- 77页文档处理时间: ~5秒

## [Unreleased]

### Planned Features

- [ ] 支持更多压缩优化算法
- [ ] 添加GUI界面
- [ ] 支持更多输出格式
- [ ] 添加Web服务接口
- [ ] 性能优化

---

## 版本号说明

- **主版本号 (MAJOR)**: 不兼容的API更改
- **次版本号 (MINOR)**: 向后兼容的新功能
- **修订号 (PATCH)**: 向后兼容的Bug修复

---

## 如何阅读本日志

- `[Added]` 新功能
- `[Changed]` 功能变更
- `[Deprecated]` 已废弃功能
- `[Removed]` 已移除功能
- `[Fixed]` Bug修复
- `[Security]` 安全相关

---

*此日志格式参考 [Keep a Changelog](https://keepachangelog.com/)*
