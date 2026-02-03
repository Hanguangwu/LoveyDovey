#!/usr/bin/env python3
"""
Lovey-Dovey 素描效果示例
演示如何使用各种素描生成效果
"""

from lovey_dovey import SketchGenerator
import os

def main():
    # 创建一个测试图像
    from PIL import Image
    import numpy as np
    
    # 生成一个更复杂的测试图像（适合素描效果）
    test_image_path = "sketch_test.jpg"
    
    # 创建彩色背景
    img = Image.new('RGB', (400, 300), color='lightblue')
    pixels = np.array(img)
    
    # 添加一些几何形状
    # 矩形
    pixels[50:150, 50:150] = [255, 0, 0]  # 红色矩形
    
    # 圆形
    center_x, center_y = 300, 100
    radius = 40
    for i in range(center_x - radius, center_x + radius):
        for j in range(center_y - radius, center_y + radius):
            if (i - center_x) ** 2 + (j - center_y) ** 2 < radius ** 2:
                pixels[j, i] = [0, 255, 0]  # 绿色圆形
    
    # 三角形
    for i in range(200, 300):
        for j in range(200 - (i - 200), 200 + (i - 200)):
            if j < 300:
                pixels[j, i] = [0, 0, 255]  # 蓝色三角形
    
    # 添加一些纹理
    for i in range(0, 400, 20):
        for j in range(250, 290):
            pixels[j, i:i+10] = [255, 255, 0]  # 黄色条纹
    
    Image.fromarray(pixels).save(test_image_path)
    print(f"创建了测试图像: {test_image_path}")
    
    # 创建素描生成器实例
    sketch_gen = SketchGenerator()
    
    # 应用各种素描效果
    sketch_methods = [
        ('pencil_sketch', '铅笔素描', {}),
        ('colored_pencil_sketch', '彩色铅笔素描', {}),
        ('charcoal_sketch', '炭笔素描', {}),
        ('cartoon_sketch', '卡通素描', {})
    ]
    
    for method_name, description, kwargs in sketch_methods:
        try:
            output_path = f"output_{method_name}.jpg"
            print(f"\n生成 {description}...")
            
            method = getattr(sketch_gen, method_name)
            result = method(test_image_path, output_path, **kwargs)
            
            print(f"✓ {description} 完成，保存到: {output_path}")
            
        except Exception as e:
            print(f"✗ {description} 失败: {e}")
    
    # 清理测试图像
    if os.path.exists(test_image_path):
        os.remove(test_image_path)
        print(f"\n清理测试图像: {test_image_path}")
    
    print("\n所有素描效果演示完成！")

if __name__ == "__main__":
    main()