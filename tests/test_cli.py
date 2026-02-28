"""
测试文件 - CLI命令行工具测试
"""

import os
import sys
import pytest
from click.testing import CliRunner
from unittest.mock import patch, MagicMock

# 添加src目录到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from pdf_compressor.cli import cli, compress, batch, info


class TestCLI:
    """CLI测试"""
    
    @pytest.fixture
    def runner(self):
        """Click测试运行器"""
        return CliRunner()
    
    def test_cli_help(self, runner):
        """测试CLI帮助信息"""
        result = runner.invoke(cli, ['--help'])
        assert result.exit_code == 0
        assert 'AutoPDF Compressor' in result.output
    
    def test_cli_version(self, runner):
        """测试CLI版本信息"""
        result = runner.invoke(cli, ['--version'])
        assert result.exit_code == 0
    

class TestCompressCommand:
    """compress命令测试"""
    
    @pytest.fixture
    def runner(self):
        return CliRunner()
    
    def test_compress_help(self, runner):
        """测试compress帮助"""
        result = runner.invoke(cli, ['compress', '--help'])
        assert result.exit_code == 0
        assert 'INPUT_FILE' in result.output
    
    def test_compress_missing_input(self, runner):
        """测试缺少输入文件"""
        result = runner.invoke(cli, ['compress'])
        assert result.exit_code != 0
    
    def test_compress_invalid_input(self, runner, tmp_path):
        """测试无效输入文件"""
        invalid_file = tmp_path / "nonexistent.pdf"
        output_file = tmp_path / "output.pdf"
        
        result = runner.invoke(cli, [
            'compress',
            str(invalid_file),
            str(output_file)
        ])
        assert result.exit_code != 1
        assert '不存在' in result.output or 'not exist' in result.output.lower()


class TestBatchCommand:
    """batch命令测试"""
    
    @pytest.fixture
    def runner(self):
        return CliRunner()
    
    def test_batch_help(self, runner):
        """测试batch帮助"""
        result = runner.invoke(cli, ['batch', '--help'])
        assert result.exit_code == 0
        assert 'INPUT_DIR' in result.output


class TestInfoCommand:
    """info命令测试"""
    
    @pytest.fixture
    def runner(self):
        return CliRunner()
    
    def test_info(self, runner):
        """测试info命令"""
        result = runner.invoke(cli, ['info'])
        assert result.exit_code == 0
        assert 'AutoPDF Compressor' in result.output
        assert 'v1.0.0' in result.output


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
