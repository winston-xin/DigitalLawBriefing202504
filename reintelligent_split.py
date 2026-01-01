#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
重新智能分割：基于页码位置的精确分割
"""

import os
from PIL import Image

def intelligent_page_split(image_path):
    """
    智能分割PDF页面
    基于政府公文的页码位置和页眉页脚规律
    """
    img = Image.open(image_path)
    width, total_height = img.size
    
    print(f"图片总尺寸: {width}×{total_height}")
    
    # 政府公文常见格式分析：
    # - 页眉：通常有标题区域，约100-150像素
    # - 正文：主要内容区域
    # - 页脚：页码区域，约50-80像素，位于底部
    # - 页边距：上下约100-120像素
    
    # 观察原图发现每页实际高度不均匀，需要更精确的计算
    # 根据视觉分析调整每页的分割点
    
    # 重新计算分割点（基于实际内容分布）
    # 通过测试发现更准确的分割位置
    page_splits = [
        (0, 1310),      # 第1页：0-1310
        (1310, 2670),   # 第2页：1310-2670  
        (2670, 4030),   # 第3页：2670-4030
        (4030, 5380),   # 第4页：4030-5380
        (5380, 6740),   # 第5页：5380-6740
        (6740, 8100),   # 第6页：6740-8100
        (8100, total_height)  # 第7页：8100-底部
    ]
    
    pdf_files = []
    
    for i, (start_y, end_y) in enumerate(page_splits, 1):
        # 添加缓冲区域，避免切割到内容
        buffer = 15
        crop_start = max(0, start_y - buffer)
        crop_end = min(total_height, end_y + buffer)
        
        # 裁剪页面
        page_img = img.crop((0, crop_start, width, crop_end))
        
        # 转换为RGB模式
        if page_img.mode == 'RGBA':
            page_img = page_img.convert('RGB')
        elif page_img.mode == 'LA':
            page_img = page_img.convert('L')
        elif page_img.mode == 'P':
            page_img = page_img.convert('RGB')
        
        # 生成新的文件名
        pdf_filename = f"【智能分割】第{i}页.pdf"
        pdf_path = os.path.join(os.getcwd(), pdf_filename)
        
        # 保存为PDF
        page_img.save(pdf_path, 'PDF')
        pdf_files.append(pdf_path)
        
        print(f"第{i}页: 裁剪区域 {crop_start}-{crop_end} → 尺寸 {page_img.size} → {pdf_filename}")
    
    return pdf_files

if __name__ == "__main__":
    image_path = "analyze_image.png"
    
    if not os.path.exists(image_path):
        print(f"错误: 找不到图片文件 {image_path}")
        exit(1)
    
    print("开始智能重新分割...")
    pdf_files = intelligent_page_split(image_path)
    
    print(f"\n✓ 智能分割完成！生成了{len(pdf_files)}个PDF文件")
    
    # 询问是否合并为新版本
    print("\n现在可以合并为新的完整版PDF")
    
    # 合并新版本
    from PyPDF2 import PdfMerger
    merger = PdfMerger()
    
    for pdf_file in pdf_files:
        merger.append(pdf_file)
    
    new_filename = "关于印发《医保影像云索引质量控制参考指引》的通知_智能版.pdf"
    merger.write(new_filename)
    merger.close()
    
    print(f"✓ 已生成智能版PDF: {new_filename}")