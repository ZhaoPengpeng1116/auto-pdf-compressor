"""
AutoPDF Compressor - Core Module
智能PDF压缩核心算法

This module provides the main compression functionality with intelligent
page-by-page analysis and adaptive compression strategies.
"""

import os
import fitz
from PIL import Image
import io
import numpy as np
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
import logging

from .constants import CompressionLevel, ContentType

logger = logging.getLogger(__name__)


@dataclass
class PageAnalysis:
    """页面分析结果数据类"""
    page_num: int
    content_type: ContentType
    complexity: float
    text_length: int
    img_count: int
    img_area: int
    page_area: int
    edge_density: float
    is_scanned: bool
    quality: int = 75
    max_width: int = 1500


@dataclass
class CompressionResult:
    """压缩结果数据类"""
    input_size: int
    output_size: int
    compression_ratio: float
    num_pages: int
    page_analyses: List[PageAnalysis]
    success: bool
    message: str = ""


class PDFCompressor:
    """
    智能PDF压缩器
    
    提供基于内容感知的自适应压缩，根据每页的实际复杂度
    动态分配压缩质量，在文件大小和清晰度之间取得最佳平衡。
    
    Example:
        >>> compressor = PDFCompressor()
        >>> result = compressor.compress("input.pdf", "output.pdf", target_size_mb=2)
        >>> print(f"压缩率: {result.compression_ratio:.1f}倍")
    """
    
    def __init__(self, verbose: bool = True):
        """
        初始化压缩器
        
        Args:
            verbose: 是否输出详细日志
        """
        self.verbose = verbose
        self.page_analyses: List[PageAnalysis] = []
        
    def _log(self, message: str):
        """输出日志"""
        if self.verbose:
            print(message)
            logger.info(message)
    
    def analyze_page(self, pdf_doc: fitz.Document, page_num: int) -> PageAnalysis:
        """
        详细分析单页内容特征
        
        Args:
            pdf_doc: PDF文档对象
            page_num: 页面索引
            
        Returns:
            PageAnalysis: 页面分析结果
        """
        page = pdf_doc[page_num]
        
        # 1. 文本分析
        text = page.get_text()
        text_length = len(text.strip())
        text_lines = len(text.split('\n'))
        
        # 2. 图像分析
        img_list = page.get_images()
        img_count = len(img_list)
        
        # 计算总图像面积
        total_img_area = 0
        for img in img_list:
            try:
                xref = img[0]
                base_image = pdf_doc.extract_image(xref)
                total_img_area += base_image['width'] * base_image['height']
            except:
                pass
        
        # 3. 页面尺寸
        page_area = page.rect.width * page.rect.height
        
        # 4. 渲染分析色彩和边缘复杂度
        pix = page.get_pixmap(matrix=fitz.Matrix(0.5, 0.5))
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        img_array = np.array(img)
        
        # 色彩多样性
        unique_colors = len(np.unique(img_array.reshape(-1, img_array.shape[2]), axis=0))
        
        # 边缘密度（细节丰富度）
        gray = np.mean(img_array, axis=2)
        edges = (np.abs(np.diff(gray, axis=0)).mean() + 
                 np.abs(np.diff(gray, axis=1)).mean())
        edge_density = edges / 255
        
        # 5. 内容类型判断
        img_ratio = total_img_area / page_area if page_area > 0 else 0
        
        if img_count == 0 and text_length > 100:
            content_type = ContentType.TEXT
        elif img_ratio > 0.5 or img_count > 10:
            content_type = ContentType.IMAGE_HEAVY
        elif img_count > 0 and text_length > 100:
            content_type = ContentType.MIXED
        elif img_count > 0:
            content_type = ContentType.IMAGE_LIGHT
        else:
            content_type = ContentType.SIMPLE
        
        # 6. 扫描件识别
        is_scanned = edge_density > 0.05 and text_length < 500
        
        # 7. 综合复杂度评分
        complexity = (
            img_count * 100 +
            unique_colors / 1000 +
            edge_density * 500 +
            text_length / 50 +
            img_ratio * 1000
        )
        
        return PageAnalysis(
            page_num=page_num,
            content_type=content_type,
            complexity=complexity,
            text_length=text_length,
            img_count=img_count,
            img_area=total_img_area,
            page_area=int(page_area),
            edge_density=edge_density,
            is_scanned=is_scanned
        )
    
    def _assign_compression_params(
        self, 
        analyses: List[PageAnalysis],
        compression_level: CompressionLevel
    ) -> List[PageAnalysis]:
        """
        根据分析结果分配压缩参数
        
        Args:
            analyses: 页面分析列表
            compression_level: 压缩级别
            
        Returns:
            包含压缩参数的页面分析列表
        """
        n = len(analyses)
        
        # 按复杂度排序
        sorted_analyses = sorted(analyses, key=lambda x: x.complexity, reverse=True)
        
        # 质量参数映射
        level_params = {
            CompressionLevel.HIGH: {'quality': (80, 95), 'width': (1800, 2400)},
            CompressionLevel.MEDIUM: {'quality': (60, 85), 'width': (1400, 2000)},
            CompressionLevel.LOW: {'quality': (40, 70), 'width': (1000, 1600)},
        }
        
        params = level_params[compression_level]
        
        for i, analysis in enumerate(sorted_analyses):
            rank_ratio = i / n
            
            # 根据内容类型确定基础质量
            if analysis.is_scanned or analysis.content_type == ContentType.IMAGE_HEAVY:
                base_quality = params['quality'][1]
                base_width = params['width'][1]
            elif analysis.content_type == ContentType.MIXED:
                base_quality = sum(params['quality']) // 2
                base_width = sum(params['width']) // 2
            elif analysis.content_type == ContentType.TEXT:
                base_quality = params['quality'][0]
                base_width = params['width'][0]
            else:
                base_quality = params['quality'][0] + 10
                base_width = params['width'][0] + 200
            
            # 根据排名微调
            if rank_ratio < 0.15:
                quality = min(base_quality + 10, 95)
                width = int(base_width * 1.1)
            elif rank_ratio < 0.35:
                quality = min(base_quality + 5, 90)
                width = base_width
            else:
                quality = base_quality
                width = int(base_width * 0.9)
            
            analysis.quality = quality
            analysis.max_width = width
        
        # 按页码顺序排序
        return sorted(analyses, key=lambda x: x.page_num)
    
    def _compress_page(
        self, 
        page: fitz.Page, 
        quality: int, 
        max_width: int
    ) -> bytes:
        """
        压缩单个页面
        
        Args:
            page: PDF页面对象
            quality: JPEG质量 (0-100)
            max_width: 最大宽度
            
        Returns:
            压缩后的图片数据
        """
        scale = max_width / max(page.rect.width, page.rect.height)
        if scale > 1:
            scale = 1
        
        mat = fitz.Matrix(scale, scale)
        pix = page.get_pixmap(matrix=mat, alpha=False)
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        
        # 处理透明通道
        if img.mode == 'RGBA':
            background = Image.new('RGB', img.size, (255, 255, 255))
            background.paste(img, mask=img.split()[3])
            img = background
        elif img.mode != 'RGB':
            img = img.convert('RGB')
        
        # 压缩
        img_buffer = io.BytesIO()
        img.save(img_buffer, format='JPEG', quality=quality, optimize=True)
        return img_buffer.getvalue()
    
    def compress(
        self,
        input_path: str,
        output_path: str,
        target_size_mb: float = 2.0,
        compression_level: CompressionLevel = CompressionLevel.MEDIUM,
        max_iterations: int = 8
    ) -> CompressionResult:
        """
        压缩PDF文件
        
        Args:
            input_path: 输入文件路径
            output_path: 输出文件路径
            target_size_mb: 目标文件大小(MB)
            compression_level: 压缩级别
            max_iterations: 最大迭代次数
            
        Returns:
            CompressionResult: 压缩结果
        """
        if not os.path.exists(input_path):
            return CompressionResult(
                input_size=0,
                output_size=0,
                compression_ratio=0,
                num_pages=0,
                page_analyses=[],
                success=False,
                message=f"输入文件不存在: {input_path}"
            )
        
        input_size = os.path.getsize(input_path)
        self._log(f"原始文件大小: {input_size / 1024 / 1024:.2f} MB")
        
        # 打开PDF
        pdf_doc = fitz.open(input_path)
        num_pages = len(pdf_doc)
        self._log(f"总页数: {num_pages}")
        
        # 分析所有页面
        self._log("\n正在分析页面内容...")
        self.page_analyses = []
        for i in range(num_pages):
            analysis = self.analyze_page(pdf_doc, i)
            self.page_analyses.append(analysis)
        
        # 统计内容类型
        type_counts = {}
        for p in self.page_analyses:
            t = p.content_type.value
            type_counts[t] = type_counts.get(t, 0) + 1
        
        self._log("\n内容类型分布:")
        for t, c in type_counts.items():
            self._log(f"  {t}: {c}页")
        
        # 分配压缩参数
        self.page_analyses = self._assign_compression_params(
            self.page_analyses, 
            compression_level
        )
        
        # 统计质量分布
        high_q = sum(1 for p in self.page_analyses if p.quality >= 80)
        mid_q = sum(1 for p in self.page_analyses if 60 <= p.quality < 80)
        low_q = sum(1 for p in self.page_analyses if p.quality < 60)
        self._log(f"\n质量分配: 高质量{high_q}页, 中等{mid_q}页, 较低{low_q}页")
        
        # 执行压缩
        self._log("\n开始压缩...")
        
        temp_path = output_path + "_temp.pdf"
        output_pdf = fitz.open()
        
        for i, analysis in enumerate(self.page_analyses):
            page = pdf_doc[analysis.page_num]
            
            img_data = self._compress_page(
                page, 
                analysis.quality, 
                analysis.max_width
            )
            
            new_page = output_pdf.new_page(
                width=page.rect.width, 
                height=page.rect.height
            )
            new_page.insert_image(page.rect, stream=img_data)
            
            if (i + 1) % 20 == 0:
                self._log(f"  已处理 {i + 1}/{num_pages} 页")
        
        # 保存
        output_pdf.save(temp_path, garbage=4, deflate=True, clean=True)
        output_pdf.close()
        pdf_doc.close()
        
        current_size = os.path.getsize(temp_path)
        target_size = target_size_mb * 1024 * 1024
        self._log(f"\n第一轮压缩后: {current_size / 1024 / 1024:.2f} MB")
        
        # 迭代优化
        if current_size > target_size:
            self._log("\n超过目标大小，自适应优化...")
            
            iteration = 0
            while current_size > target_size and iteration < max_iterations:
                temp_pdf = fitz.open(temp_path)
                new_output = fitz.open()
                
                # 动态调整压缩强度
                if iteration < 3:
                    scale_factor = 0.90 - iteration * 0.05
                    quality = 50 - iteration * 5
                elif iteration < 5:
                    scale_factor = 0.80
                    quality = 40
                else:
                    scale_factor = 0.75
                    quality = 35
                
                for page in temp_pdf:
                    rect = page.rect
                    pix = page.get_pixmap(matrix=fitz.Matrix(scale_factor, scale_factor))
                    img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
                    
                    if img.mode != 'RGB':
                        img = img.convert('RGB')
                    
                    img_buffer = io.BytesIO()
                    img.save(img_buffer, format='JPEG', quality=quality, optimize=True)
                    
                    new_page = new_output.new_page(width=rect.width, height=rect.height)
                    new_page.insert_image(rect, stream=img_buffer.getvalue())
                
                new_temp = output_path + f"_iter{iteration}.pdf"
                new_output.save(new_temp, garbage=4, deflate=True, clean=True)
                new_output.close()
                temp_pdf.close()
                
                os.remove(temp_path)
                os.rename(new_temp, temp_path)
                
                current_size = os.path.getsize(temp_path)
                self._log(f"  迭代{iteration+1}: {current_size / 1024 / 1024:.2f} MB")
                iteration += 1
        
        # 移动到最终位置
        if os.path.exists(output_path):
            os.remove(output_path)
        os.rename(temp_path, output_path)
        
        output_size = os.path.getsize(output_path)
        compression_ratio = input_size / output_size if output_size > 0 else 0
        
        self._log(f"\n最终大小: {output_size / 1024 / 1024:.2f} MB")
        self._log(f"压缩率: {compression_ratio:.1f}倍")
        
        return CompressionResult(
            input_size=input_size,
            output_size=output_size,
            compression_ratio=compression_ratio,
            num_pages=num_pages,
            page_analyses=self.page_analyses,
            success=True,
            message="压缩成功"
        )
    
    def get_page_report(self) -> str:
        """获取页面分析报告"""
        if not self.page_analyses:
            return "无可用分析数据"
        
        lines = ["=" * 60, "页面分析报告", "=" * 60, ""]
        
        for analysis in self.page_analyses[:10]:  # 只显示前10页
            lines.append(f"第{analysis.page_num + 1}页:")
            lines.append(f"  类型: {analysis.content_type.value}")
            lines.append(f"  复杂度: {analysis.complexity:.2f}")
            lines.append(f"  文字: {analysis.text_length}字符")
            lines.append(f"  图片: {analysis.img_count}张")
            lines.append(f"  边缘密度: {analysis.edge_density:.3f}")
            lines.append(f"  压缩质量: {analysis.quality}")
            lines.append("")
        
        return "\n".join(lines)
