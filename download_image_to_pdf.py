#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
下载微信图片并转换为PDF文件
"""

import requests
import os
from PIL import Image
from io import BytesIO

def download_and_convert_to_pdf(image_url, output_filename):
    try:
        # 设置请求头，模拟浏览器访问
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        print(f"正在下载图片: {image_url}")
        
        # 下载图片
        response = requests.get(image_url, headers=headers, timeout=30)
        response.raise_for_status()
        
        # 检查响应内容
        if not response.content:
            print("错误：下载的内容为空")
            return False
            
        print(f"图片下载成功，大小: {len(response.content)} bytes")
        
        # 保存原图片文件
        img_path = os.path.join(os.getcwd(), "temp_image.png")
        with open(img_path, 'wb') as f:
            f.write(response.content)
        print(f"原图片已保存为: {img_path}")
        
        # 使用PIL打开图片并转换为PDF
        try:
            image = Image.open(img_path)
            
            # 如果是RGBA模式，转换为RGB（PDF不支持透明度）
            if image.mode == 'RGBA':
                image = image.convert('RGB')
            elif image.mode == 'LA':
                image = image.convert('L')
            elif image.mode == 'P':
                image = image.convert('RGB')
                
            print(f"图片信息: 格式={image.format}, 尺寸={image.size}, 模式={image.mode}")
            
            # 保存为PDF
            pdf_path = os.path.join(os.getcwd(), output_filename)
            image.save(pdf_path, 'PDF')
            
            print(f"PDF文件已成功保存到: {pdf_path}")
            print(f"PDF文件大小: {os.path.getsize(pdf_path)} bytes")
            
            # 删除临时图片文件
            os.remove(img_path)
            
            return True
            
        except Exception as e:
            print(f"图片处理失败: {str(e)}")
            return False
                
    except requests.exceptions.RequestException as e:
        print(f"下载失败: {str(e)}")
        return False
    except Exception as e:
        print(f"发生未知错误: {str(e)}")
        return False

if __name__ == "__main__":
    # 图片URL
    image_url = "https://mmbiz.qpic.cn/mmbiz_png/KgkGWWibIobYn9jRsIh3ZA3bJ5J9LozdJQ33E5R4IibBGKiaUAcOQRccGRknUuWwa4XXQyE9sysfyhWyeFl8icy5LQ/640?wx_fmt=png&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=0"
    
    # 输出PDF文件名
    output_pdf = "微信文章图片.pdf"
    
    print("开始执行图片下载和PDF转换...")
    success = download_and_convert_to_pdf(image_url, output_pdf)
    
    if success:
        print("\n✓ 任务完成！图片已成功转换为PDF文件。")
    else:
        print("\n✗ 任务失败！请检查网络连接或图片URL是否有效。")
    
    print("程序执行完毕。")