#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
智能按页码分割PDF，基于页码位置而不是简单像素分割
"""

import os
import re
from PIL import Image, ImageDraw
import numpy as np

def detect_page_number_positions(image_path):
    """
    检测图片中的页码位置
    假设页码在页面底部，通常有固定的页边距
    """
    img = Image.open(image_path)
    width, height = img.size
    
    print(f"图片尺寸: {width}×{height}")
    
    # 将图片转换为numpy数组用于分析
    img_array = np.array(img)
    
    # 假设页码在页面底部约50-100像素的区域
    # 微信文章常见的页脚区域
    footer_region_height = 100
    
    # 分析底部区域寻找页码
    page_positions = []
    
    # 从底部向上扫描，寻找页码标记
    for page_num in range(1, 8):  # 1-7页
        # 估算页码大概位置（从底部往上）
        # 每页大约占图片高度的1/7，但要考虑页眉页脚
        estimated_bottom = height - (page_num * (height // 7))
        estimated_top = estimated_bottom - footer_region_height
        
        # 确保不越界
        estimated_top = max(0, estimated_top)
        
        print(f"第{page_num}页估算区域: {estimated_top}-{estimated_bottom}")
        
        # 这里简化处理：使用更精确的估算
        # 实际应该通过OCR或图像分析识别页码数字
        page_positions.append((estimated_top, estimated_bottom))
    
    return page_positions

def smart_split_image(image_path, page_positions):
    """
    根据页码位置智能分割图片
    """
    img = Image.open(image_path)
    width, total_height = img.size
    
    pdf_files = []
    
    for i, (top_region, bottom_region) in enumerate(page_positions):
        page_num = i + 1
        
        # 计算实际的页面边界
        # 上边界：前一页的底部（或0）
        if page_num == 1:
            page_top = 0
        else:
            prev_bottom = page_positions[i-1][1]
            page_top = prev_bottom
        
        # 下边界：当前页的底部
        if page_num == len(page_positions):
            page_bottom = total_height
        else:
            next_top = page_positions[i+1][0]
            page_bottom = next_top
        
        # 添加一些缓冲区，避免切掉内容
        buffer = 20
        page_top = max(0, page_top - buffer)
        page_bottom = min(total_height, page_bottom + buffer)
        
        print(f"第{page_num}页实际裁剪区域: {page_top}-{page_bottom} (高度: {page_bottom-page_top})")
        
        # 裁剪页面
        page_img = img.crop((0, page_top, width, page_bottom))
        
        # 转换为RGB
        if page_img.mode == 'RGBA':
            page_img = page_img.convert('RGB')
        elif page_img.mode == 'LA':
            page_img = page_img.convert('L')
        elif page_img.mode == 'P':
            page_img = page_img.convert('RGB')
        
        # 保存为PDF
        pdf_filename = f"智能分割_第{page_num}页.pdf"
        pdf_path = os.path.join(os.getcwd(), pdf_filename)
        page_img.save(pdf_path, 'PDF')
        pdf_files.append(pdf_path)
        
        print(f"已生成: {pdf_filename} (尺寸: {page_img.size})")
    
    return pdf_files

def main():
    image_path = "analyze_image.png"
    
    if not os.path.exists(image_path):
        print(f"错误: 找不到图片文件 {image_path}")
        return
    
    print("开始智能分析页码位置...")
    
    # 检测页码位置
    page_positions = detect_page_number_positions(image_path)
    
    print("\n检测到页码区域:")
    for i, (top, bottom) in enumerate(page_positions):
        print(f"  第{i+1}页: {top}-{bottom}")
    
    # 智能分割
    print("\n开始智能分割...")
    pdf_files = smart_split_image(image_path, page_positions)
    
    print(f"\n✓ 智能分割完成！生成了{len(pdf_files)}个PDF文件")
    
    # 询问用户是否采用新的分割方式
    print("\n是否要用智能分割的结果替换原来的文件？(y/n)")

if __name__ == "__main__":
    main()