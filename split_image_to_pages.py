#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
将长图分割为7个页面，每个页面单独生成PDF
"""

import os
from PIL import Image

def split_image_to_pages(image_path, num_pages=7):
    # 打开原图
    img = Image.open(image_path)
    width, total_height = img.size
    
    print("原图尺寸:", width, "×", total_height, "像素")
    
    # 计算每页的高度
    page_height = total_height // num_pages
    print("每页高度:", page_height, "像素 (", num_pages, "页)")
    
    # 存储生成的PDF文件路径
    pdf_files = []
    
    # 分割图片并生成PDF
    for i in range(num_pages):
        # 计算裁剪区域
        left = 0
        top = i * page_height
        right = width
        
        # 最后一页包含剩余的所有像素
        if i == num_pages - 1:
            bottom = total_height
        else:
            bottom = (i + 1) * page_height
        
        # 裁剪图片
        page_img = img.crop((left, top, right, bottom))
        
        # 转换为RGB模式（PDF不支持RGBA）
        if page_img.mode == 'RGBA':
            page_img = page_img.convert('RGB')
        elif page_img.mode == 'LA':
            page_img = page_img.convert('L')
        elif page_img.mode == 'P':
            page_img = page_img.convert('RGB')
        
        # 生成PDF文件名
        pdf_filename = "微信文章图片_第" + str(i+1) + "页.pdf"
        pdf_path = os.path.join(os.getcwd(), pdf_filename)
        
        # 保存为PDF
        page_img.save(pdf_path, 'PDF')
        pdf_files.append(pdf_path)
        
        print("第", i+1, "页: 尺寸=", page_img.size, ", 保存为:", pdf_filename)
    
    return pdf_files

if __name__ == "__main__":
    # 源图片路径
    source_image = "source_image.png"
    
    if not os.path.exists(source_image):
        print("错误: 找不到源图片文件", source_image)
        exit(1)
    
    print("开始分割图片为7个页面...")
    pdf_files = split_image_to_pages(source_image, 7)
    
    print("\\n✓ 分割完成！共生成", len(pdf_files), "个PDF文件:")
    for pdf_file in pdf_files:
        file_size = os.path.getsize(pdf_file)
        print("  - ", os.path.basename(pdf_file), "(", file_size, "bytes)")
    
    print("\\n所有页面PDF文件已保存在当前文件夹。")