#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
AutoPDF Compressor 使用示例

这个脚本演示了如何使用AutoPDF Compressor进行PDF压缩。
"""

import os
import sys

# 确保可以导入pdf_compressor模块
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from pdf_compressor import PDFCompressor, CompressionLevel


def example_basic_compression():
    """基本压缩示例"""
    print("=" * 60)
    print("示例1: 基本压缩")
    print("=" * 60)
    
    # 创建压缩器
    compressor = PDFCompressor(verbose=True)
    
    # 执行压缩
    # 注意：请替换为实际存在的PDF文件路径
    result = compressor.compress(
        input_path="input.pdf",        # 替换为你的输入文件
        output_path="output.pdf",      # 输出文件
        target_size_mb=2.0,            # 目标大小 2MB
        compression_level=CompressionLevel.MEDIUM
    )
    
    print(f"\n结果:")
    print(f"  成功: {result.success}")
    print(f"  压缩率: {result.compression_ratio:.1f}倍")
    print(f"  节省空间: {(1-result.output_size/result.input_size)*100:.1f}%")


def example_high_quality():
    """高质量压缩示例"""
    print("\n" + "=" * 60)
    print("示例2: 高质量压缩")
    print("=" * 60)
    
    compressor = PDFCompressor(verbose=True)
    
    result = compressor.compress(
        input_path="input.pdf",
        output_path="output_high.pdf",
        target_size_mb=5.0,    # 允许更大的文件以获得更高质量
        compression_level=CompressionLevel.HIGH
    )
    
    print(f"\n高质量压缩结果:")
    print(f"  压缩率: {result.compression_ratio:.1f}倍")


def example_batch_processing():
    """批量处理示例"""
    print("\n" + "=" * 60)
    print("示例3: 批量处理")
    print("=" * 60)
    
    import glob
    
    input_dir = "./pdfs"
    output_dir = "./compressed"
    
    # 创建输出目录
    os.makedirs(output_dir, exist_ok=True)
    
    # 获取所有PDF文件
    pdf_files = glob.glob(os.path.join(input_dir, "*.pdf"))
    
    if not pdf_files:
        print(f"在 {input_dir} 中未找到PDF文件")
        return
    
    print(f"找到 {len(pdf_files)} 个PDF文件\n")
    
    compressor = PDFCompressor(verbose=True)
    success_count = 0
    
    for pdf_file in pdf_files:
        filename = os.path.basename(pdf_file)
        output_file = os.path.join(output_dir, f"compressed_{filename}")
        
        print(f"处理: {filename}")
        
        result = compressor.compress(
            input_path=pdf_file,
            output_path=output_file,
            target_size_mb=2.0,
            compression_level=CompressionLevel.MEDIUM
        )
        
        if result.success:
            print(f"  ✓ 完成! {result.compression_ratio:.1f}倍")
            success_count += 1
    
    print(f"\n批量处理完成: {success_count}/{len(pdf_files)} 成功")


def example_page_analysis():
    """页面分析示例"""
    print("\n" + "=" * 60)
    print("示例4: 页面分析")
    print("=" * 60)
    
    compressor = PDFCompressor(verbose=True)
    
    # 只分析不压缩
    print("分析页面内容...")
    
    # 注意：这个示例需要实际文件
    # result = compressor.compress("input.pdf", "output.pdf")
    # print(compressor.get_page_report())


def main():
    """主函数"""
    print("""
    ╔════════════════════════════════════════════════════════════╗
    ║         AutoPDF Compressor 使用示例                       ║
    ╚════════════════════════════════════════════════════════════╝
    """)
    
    # 运行示例
    try:
        # 示例1: 基本压缩
        example_basic_compression()
        
        # 示例2: 高质量压缩
        # example_high_quality()
        
        # 示例3: 批量处理
        # example_batch_processing()
        
        # 示例4: 页面分析
        # example_page_analysis()
        
    except FileNotFoundError:
        print("\n错误: 请将示例中的 'input.pdf' 替换为实际存在的PDF文件路径")
    except Exception as e:
        print(f"\n错误: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
