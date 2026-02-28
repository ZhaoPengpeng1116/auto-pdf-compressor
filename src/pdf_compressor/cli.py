"""
AutoPDF Compressor - CLI Module
命令行接口模块
"""

import click
import os
import sys
from pathlib import Path

from .core import PDFCompressor
from .constants import CompressionLevel, __version__


def validate_input_file(ctx, param, value):
    """验证输入文件"""
    if value is None:
        return None
    if not os.path.exists(value):
        raise click.BadParameter(f"文件不存在: {value}")
    if not value.lower().endswith('.pdf'):
        raise click.BadParameter(f"仅支持PDF文件: {value}")
    return value


def validate_output_file(ctx, param, value):
    """验证输出文件"""
    if value is None:
        return None
    output_dir = os.path.dirname(value)
    if output_dir and not os.path.exists(output_dir):
        raise click.BadParameter(f"输出目录不存在: {output_dir}")
    return value


@click.group()
@click.version_option(version=__version__, prog_name="AutoPDF Compressor")
def cli():
    """
    AutoPDF Compressor - 智能PDF压缩工具
    
    基于内容感知的自适应压缩算法，在文件大小和清晰度之间取得最佳平衡。
    """
    pass


@cli.command()
@click.argument(
    'input_file', 
    type=click.Path(exists=True),
    callback=validate_input_file
)
@click.argument(
    'output_file',
    type=click.Path(),
    callback=validate_output_file
)
@click.option(
    '-s', '--target-size',
    type=float,
    default=2.0,
    help='目标文件大小 (MB) [默认: 2.0]'
)
@click.option(
    '-l', '--level',
    type=click.Choice(['high', 'medium', 'low'], case_sensitive=False),
    default='medium',
    help='压缩级别 [默认: medium]'
)
@click.option(
    '-v', '--verbose',
    is_flag=True,
    help='显示详细日志'
)
@click.option(
    '-q', '--quiet',
    is_flag=True,
    help='安静模式 (仅显示结果)'
)
@click.option(
    '--report',
    is_flag=True,
    help='显示页面分析报告'
)
def compress(
    input_file: str,
    output_file: str,
    target_size: float,
    level: str,
    verbose: bool,
    quiet: bool,
    report: bool
):
    """
    压缩PDF文件
    
    INPUT_FILE: 输入的PDF文件路径
    OUTPUT_FILE: 输出的压缩后文件路径
    
    示例:
    
      \b
      pdf-compress input.pdf output.pdf
      pdf-compress input.pdf output.pdf -s 3
      pdf-compress input.pdf output.pdf -l high
      pdf-compress input.pdf output.pdf -s 2 -v
    """
    # 设置详细模式
    verbose = verbose or report
    
    # 创建压缩器
    compressor = PDFCompressor(verbose=verbose)
    
    # 获取压缩级别
    compression_level = CompressionLevel(level)
    
    # 执行压缩
    try:
        result = compressor.compress(
            input_path=input_file,
            output_path=output_file,
            target_size_mb=target_size,
            compression_level=compression_level
        )
        
        if result.success:
            # 显示结果
            if not quiet:
                click.echo("\n" + "=" * 50)
                click.echo("压缩完成!")
                click.echo("=" * 50)
                click.echo(f"原始大小:   {result.input_size / 1024 / 1024:.2f} MB")
                click.echo(f"压缩后大小: {result.output_size / 1024 / 1024:.2f} MB")
                click.echo(f"压缩率:     {result.compression_ratio:.1f}倍")
                click.echo(f"节省空间:   {(1 - result.output_size/result.input_size)*100:.1f}%")
                click.echo(f"总页数:     {result.num_pages}")
                click.echo("=" * 50)
            
            # 显示报告
            if report:
                click.echo("\n" + compressor.get_page_report())
            
            sys.exit(0)
        else:
            click.echo(f"错误: {result.message}", err=True)
            sys.exit(1)
            
    except Exception as e:
        click.echo(f"压缩失败: {str(e)}", err=True)
        if verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)


@cli.command()
@click.argument(
    'input_dir',
    type=click.Path(exists=True, file_okay=False)
)
@click.argument(
    'output_dir',
    type=click.Path()
)
@click.option(
    '-s', '--target-size',
    type=float,
    default=2.0,
    help='目标文件大小 (MB) [默认: 2.0]'
)
@click.option(
    '-l', '--level',
    type=click.Choice(['high', 'medium', 'low'], case_sensitive=False),
    default='medium',
    help='压缩级别 [默认: medium]'
)
@click.option(
    '-r', '--recursive',
    is_flag=True,
    help='递归处理子目录'
)
@click.option(
    '-o', '--overwrite',
    is_flag=True,
    help='覆盖已存在的文件'
)
def batch(
    input_dir: str,
    output_dir: str,
    target_size: float,
    level: str,
    recursive: bool,
    overwrite: bool
):
    """
    批量压缩PDF文件
    
    INPUT_DIR: 包含PDF文件的输入目录
    OUTPUT_DIR: 输出目录
    
    示例:
    
    \b
        pdf-compress batch ./pdfs ./compressed
        pdf-compress batch ./pdfs ./compressed -s 3 -r
    """
    # 创建输出目录
    os.makedirs(output_dir, exist_ok=True)
    
    # 查找所有PDF文件
    pattern = "**/*.pdf" if recursive else "*.pdf"
    pdf_files = list(Path(input_dir).glob(pattern))
    
    if not pdf_files:
        click.echo(f"在 {input_dir} 中未找到PDF文件")
        sys.exit(1)
    
    click.echo(f"找到 {len(pdf_files)} 个PDF文件\n")
    
    # 压缩级别
    compression_level = CompressionLevel(level)
    
    # 统计
    success_count = 0
    fail_count = 0
    
    # 逐个压缩
    for pdf_file in pdf_files:
        output_file = os.path.join(
            output_dir, 
            pdf_file.stem + "_compressed.pdf"
        )
        
        if os.path.exists(output_file) and not overwrite:
            click.echo(f"跳过 (已存在): {pdf_file.name}")
            continue
        
        click.echo(f"处理: {pdf_file.name}...", nl=False)
        
        try:
            compressor = PDFCompressor(verbose=False)
            result = compressor.compress(
                input_path=str(pdf_file),
                output_path=output_file,
                target_size_mb=target_size,
                compression_level=compression_level
            )
            
            if result.success:
                click.echo(
                    f" 完成! {result.input_size/1024/1024:.1f}MB -> "
                    f"{result.output_size/1024/1024:.1f}MB "
                    f"({result.compression_ratio:.1f}倍)"
                )
                success_count += 1
            else:
                click.echo(f" 失败: {result.message}")
                fail_count += 1
                
        except Exception as e:
            click.echo(f" 失败: {str(e)}")
            fail_count += 1
    
    # 显示统计
    click.echo("\n" + "=" * 50)
    click.echo(f"批量处理完成!")
    click.echo(f"成功: {success_count}, 失败: {fail_count}")
    click.echo("=" * 50)


@cli.command()
def info():
    """显示版本和作者信息"""
    from .constants import __version__, __author__, __license__
    
    click.echo(f"AutoPDF Compressor v{__version__}")
    click.echo(f"作者: {__author__}")
    click.echo(f"许可证: {__license__}")
    click.echo("\n压缩级别:")
    for level in CompressionLevel:
        click.echo(f"  {level.value:10} - {level.description} (DPI: {level.dpi})")


def main():
    """主入口"""
    cli()


if __name__ == "__main__":
    main()
