"""
测试文件 - PDF压缩器核心功能测试
"""

import os
import sys
import pytest
from unittest.mock import Mock, patch, MagicMock
import io

# 添加src目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from pdf_compressor.core import PDFCompressor, PageAnalysis
from pdf_compressor.constants import CompressionLevel, ContentType


class TestConstants:
    """常量测试"""
    
    def test_compression_level(self):
        """测试压缩级别"""
        assert CompressionLevel.HIGH.value == "high"
        assert CompressionLevel.MEDIUM.value == "medium"
        assert CompressionLevel.LOW.value == "low"
    
    def test_compression_level_dpi(self):
        """测试压缩级别DPI"""
        assert CompressionLevel.HIGH.dpi == 300
        assert CompressionLevel.MEDIUM.dpi == 150
        assert CompressionLevel.LOW.dpi == 72
    
    def test_content_type(self):
        """测试内容类型"""
        assert ContentType.TEXT.value == "text"
        assert ContentType.IMAGE_HEAVY.value == "image_heavy"
        assert ContentType.MIXED.value == "mixed"


class TestPageAnalysis:
    """页面分析测试"""
    
    def test_page_analysis_creation(self):
        """测试页面分析对象创建"""
        analysis = PageAnalysis(
            page_num=0,
            content_type=ContentType.TEXT,
            complexity=100.0,
            text_length=500,
            img_count=0,
            img_area=0,
            page_area=50000,
            edge_density=0.02,
            is_scanned=False
        )
        
        assert analysis.page_num == 0
        assert analysis.content_type == ContentType.TEXT
        assert analysis.complexity == 100.0


class TestCompressorInit:
    """压缩器初始化测试"""
    
    def test_compressor_creation(self):
        """测试压缩器创建"""
        compressor = PDFCompressor()
        assert compressor.verbose == True
        assert compressor.page_analyses == []
    
    def test_compressor_creation_with_verbose_false(self):
        """测试压缩器创建（verbose=False）"""
        compressor = PDFCompressor(verbose=False)
        assert compressor.verbose == False


class TestCompressorMethods:
    """压缩器方法测试"""
    
    def test_log_method(self):
        """测试日志方法"""
        compressor = PDFCompressor(verbose=True)
        
        # 捕获输出
        with patch('sys.stdout', new_callable=io.StringIO) as mock_stdout:
            compressor._log("Test message")
            output = mock_stdout.getvalue()
            assert "Test message" in output
    
    def test_log_method_quiet_mode(self):
        """测试日志方法（安静模式）"""
        compressor = PDFCompressor(verbose=False)
        
        # 不会抛出异常
        compressor._log("Test message")


# 集成测试标记
integration = pytest.mark.integration


@pytest.mark.integration
class TestFullCompression:
    """完整压缩流程测试（需要实际PDF文件）"""
    
    @pytest.fixture
    def sample_pdf_path(self):
        """示例PDF路径fixture"""
        # 可以添加实际的测试PDF路径
        return None
    
    def test_compress_nonexistent_file(self):
        """测试压缩不存在的文件"""
        compressor = PDFCompressor(verbose=False)
        result = compressor.compress(
            input_path="nonexistent.pdf",
            output_path="output.pdf"
        )
        
        assert result.success == False
        assert "不存在" in result.message


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
