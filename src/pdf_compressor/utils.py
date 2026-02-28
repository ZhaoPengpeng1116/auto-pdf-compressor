"""
AutoPDF Compressor - Utils Module
工具函数模块
"""

import os
import logging
from typing import Optional
from pathlib import Path


def setup_logging(verbose: bool = False, log_file: Optional[str] = None):
    """
    配置日志
    
    Args:
        verbose: 是否显示详细日志
        log_file: 日志文件路径
    """
    level = logging.DEBUG if verbose else logging.INFO
    
    handlers = [logging.StreamHandler()]
    if log_file:
        handlers.append(logging.FileHandler(log_file, encoding='utf-8'))
    
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=handlers
    )


def get_file_size_mb(file_path: str) -> float:
    """
    获取文件大小 (MB)
    
    Args:
        file_path: 文件路径
        
    Returns:
        文件大小 (MB)
    """
    if not os.path.exists(file_path):
        return 0.0
    return os.path.getsize(file_path) / (1024 * 1024)


def format_size(size_bytes: int) -> str:
    """
    格式化文件大小
    
    Args:
        size_bytes: 字节数
        
    Returns:
        格式化后的大小字符串
    """
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.2f} TB"


def ensure_dir(directory: str) -> str:
    """
    确保目录存在
    
    Args:
        directory: 目录路径
        
    Returns:
        目录路径
    """
    os.makedirs(directory, exist_ok=True)
    return directory


def is_pdf_file(file_path: str) -> bool:
    """
    检查是否为PDF文件
    
    Args:
        file_path: 文件路径
        
    Returns:
        是否为PDF文件
    """
    return file_path.lower().endswith('.pdf') and os.path.isfile(file_path)


def get_pdf_files(directory: str, recursive: bool = False) -> list:
    """
    获取目录中的所有PDF文件
    
    Args:
        directory: 目录路径
        recursive: 是否递归搜索
        
    Returns:
        PDF文件路径列表
    """
    path = Path(directory)
    pattern = "**/*.pdf" if recursive else "*.pdf"
    return [str(p) for p in path.glob(pattern) if p.is_file()]


def calculate_compression_ratio(original_size: int, compressed_size: int) -> float:
    """
    计算压缩率
    
    Args:
        original_size: 原始大小
        compressed_size: 压缩后大小
        
    Returns:
        压缩率
    """
    if compressed_size == 0:
        return 0.0
    return original_size / compressed_size


def estimate_compression_potential(file_path: str) -> dict:
    """
    估算压缩潜力
    
    Args:
        file_path: 文件路径
        
    Returns:
        估算结果字典
    """
    size_mb = get_file_size_mb(file_path)
    
    # 基于文件大小的粗略估算
    if size_mb < 1:
        potential = "低 (文件已较小)"
        estimated_ratio = 1.5
    elif size_mb < 5:
        potential = "中 (有压缩空间)"
        estimated_ratio = 3.0
    elif size_mb < 20:
        potential = "高 (大量可压缩内容)"
        estimated_ratio = 8.0
    else:
        potential = "很高 (超大文件)"
        estimated_ratio = 15.0
    
    return {
        "file_size_mb": size_mb,
        "compression_potential": potential,
        "estimated_ratio": estimated_ratio,
        "estimated_output_mb": size_mb / estimated_ratio
    }
