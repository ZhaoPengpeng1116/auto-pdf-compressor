"""
AutoPDF Compressor

基于内容感知的智能PDF压缩工具。
在文件大小和视觉质量之间取得最佳平衡。

主要功能:
    - 智能页面分析 (内容类型识别、复杂度评估)
    - 自适应压缩 (根据页面特征动态分配压缩质量)
    - 批量处理 (支持文件夹批量压缩)
    - 命令行界面 (友好的CLI工具)

使用示例:
    
    \b
    # 命令行使用
    pdf-compress input.pdf output.pdf -s 2
    
    # 代码中使用
    >>> from pdf_compressor import PDFCompressor
    >>> compressor = PDFCompressor()
    >>> result = compressor.compress("input.pdf", "output.pdf", target_size_mb=2)
    >>> print(f"压缩率: {result.compression_ratio:.1f}倍")
"""

from .core import PDFCompressor, CompressionResult, PageAnalysis
from .constants import (
    CompressionLevel,
    ContentType,
    __version__,
    __author__,
    __license__
)

__all__ = [
    "PDFCompressor",
    "CompressionResult", 
    "PageAnalysis",
    "CompressionLevel",
    "ContentType",
    "__version__",
    "__author__",
    "__license__",
]

__title__ = "auto-pdf-compressor"
__description__ = "智能PDF压缩工具 (Smart PDF Compressor)"
__url__ = "https://github.com/ZhaoPengpeng1116/auto-pdf-compressor"
