"""
AutoPDF Compressor - Constants Module
常量定义模块
"""

from enum import Enum


class CompressionLevel(Enum):
    """压缩级别"""
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    
    @property
    def description(self) -> str:
        """压缩级别描述"""
        descriptions = {
            "high": "最高质量 (Pre-press)",
            "medium": "均衡质量 (E-book)",
            "low": "最小体积 (Screen)"
        }
        return descriptions.get(self.value, "")
    
    @property
    def dpi(self) -> int:
        """推荐的DPI"""
        dpi_map = {
            "high": 300,
            "medium": 150,
            "low": 72
        }
        return dpi_map.get(self.value, 150)


class ContentType(Enum):
    """页面内容类型"""
    TEXT = "text"              # 纯文本
    IMAGE_LIGHT = "image_light"  # 轻图片
    MIXED = "mixed"            # 图文混排
    IMAGE_HEAVY = "image_heavy"  # 重图片
    SIMPLE = "simple"          # 简单页面
    
    @property
    def priority(self) -> int:
        """质量优先级 (越高越需要高质量)"""
        priority_map = {
            "image_heavy": 5,
            "mixed": 4,
            "image_light": 3,
            "text": 2,
            "simple": 1
        }
        return priority_map.get(self.value, 1)


# 默认配置
DEFAULT_QUALITY = 75
DEFAULT_MAX_WIDTH = 1500
DEFAULT_TARGET_SIZE_MB = 2.0
DEFAULT_MAX_ITERATIONS = 8

# 支持的文件格式
SUPPORTED_EXTENSIONS = [".pdf"]

# 版本信息
__version__ = "1.0.0"
__author__ = "AutoPDF Team"
__license__ = "MIT"
