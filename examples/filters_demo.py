#!/usr/bin/env python3
"""
Lovey-Dovey 图像滤镜示例
演示如何使用各种图像滤镜效果
"""

from lovey_dovey import ImageFilters
import os

def main():
    # 创建一个测试图像
    from PIL import Image
    import numpy as np
    
    # 生成一个彩色测试图像
    test_image_path = "test_image.jpg"
    img = Image.new('RGB', (400, 300), color='blue')
    
    # 添加一些图案
    pixels = np.array(img)
    center_x, center_y = 200, 150
    for i in range(center_x - 50, center_x + 50):
        for j in range(center_y - 50, center_y + 50):
            if (i - center_x) ** 2 + (j - center_y) ** 2 < 2500:
                pixels[j, i] = [255, 255, 0]  # 黄色圆形
    
    Image.fromarray(pixels).save(test_image_path)
    print(f"创建了测试图像: {test_image_path}")
    
    # 创建滤镜实例
    filters = ImageFilters()
    
    # 应用各种滤镜
    filter_types = [
        ('grayscale', '灰度滤镜'),
        ('vintage', '怀旧滤镜'),
        ('emboss', '浮雕滤镜'),
        ('blur', '模糊滤镜'),
        ('sharpen', '锐化滤镜'),
        ('edge_detection', '边缘检测')
    ]
    
    for filter_type, description in filter_types:
        try:
            output_path = f"output_{filter_type}.jpg"
            print(f"\n应用 {description}...")
            
            if filter_type == 'blur':
                result = filters.blur(test_image_path, output_path)
            elif filter_type == 'edge_detection':
                result = filters.edge_detection(test_image_path, output_path)
            else:
                result = filters.apply_filter(test_image_path, filter_type, output_path)
            
            print(f"✓ {description} 完成，保存到: {output_path}")
            
        except Exception as e:
            print(f"✗ {description} 失败: {e}")
    
    # 清理测试图像
    if os.path.exists(test_image_path):
        os.remove(test_image_path)
        print(f"\n清理测试图像: {test_image_path}")
    
    print("\n所有滤镜演示完成！")

if __name__ == "__main__":
    main()