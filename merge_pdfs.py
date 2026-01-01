#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
合并多个PDF文件为一个PDF文档
"""

import os
from PyPDF2 import PdfMerger

def merge_pdfs(pdf_files, output_filename):
    # 创建PDF合并器
    merger = PdfMerger()
    
    print("开始合并PDF文件...")
    
    # 按顺序添加PDF文件
    for i, pdf_file in enumerate(pdf_files, 1):
        if os.path.exists(pdf_file):
            merger.append(pdf_file)
            file_size = os.path.getsize(pdf_file)
            print("已添加第", i, "个文件:", os.path.basename(pdf_file), "(", file_size, "bytes)")
        else:
            print("警告: 文件不存在 -", pdf_file)
    
    # 保存合并后的PDF
    merger.write(output_filename)
    merger.close()
    
    # 检查合并后的文件
    if os.path.exists(output_filename):
        final_size = os.path.getsize(output_filename)
        print("\\n✓ 合并完成! 输出文件:", output_filename, "(", final_size, "bytes)")
        return True
    else:
        print("\\n✗ 合并失败!")
        return False

if __name__ == "__main__":
    # 要合并的PDF文件列表（按页码顺序）
    pdf_files = [
        "微信文章图片_第1页.pdf",
        "微信文章图片_第2页.pdf", 
        "微信文章图片_第3页.pdf",
        "微信文章图片_第4页.pdf",
        "微信文章图片_第5页.pdf",
        "微信文章图片_第6页.pdf",
        "微信文章图片_第7页.pdf"
    ]
    
    # 输出文件名
    output_filename = "微信文章图片_完整版.pdf"
    
    # 检查所有文件是否存在
    missing_files = [f for f in pdf_files if not os.path.exists(f)]
    if missing_files:
        print("错误: 以下文件不存在:")
        for f in missing_files:
            print("  -", f)
        exit(1)
    
    # 合并PDF
    success = merge_pdfs(pdf_files, output_filename)
    
    if success:
        print("\\n所有PDF文件已按顺序合并完成！")
    else:
        print("\\n合并过程中出现错误。")