#!/usr/bin/env python3
"""
Lovey-Dovey 综合示例
演示如何结合使用所有功能
"""

from lovey_dovey import ImageFilters, SketchGenerator, QRCodeGenerator
import os

def main():
    print("Lovey-Dovey 综合功能演示")
    print("=" * 50)
    
    # 1. 创建原始图像
    from PIL import Image, ImageDraw, ImageFont
    import numpy as np
    
    original_image = "original.jpg"
    img = Image.new('RGB', (600, 400), color='lightblue')
    draw = ImageDraw.Draw(img)
    
    # 绘制一些图案
    draw.rectangle([50, 50, 250, 200], fill='red', outline='black', width=3)
    draw.ellipse([350, 50, 550, 200], fill='green', outline='black', width=3)
    draw.polygon([(150, 250), (250, 350), (50, 350)], fill='yellow', outline='black', width=3)
    
    # 添加文字
    try:
        font = ImageFont.load_default()
        draw.text((200, 20), "Lovey-Dovey Demo", fill='black', font=font)
    except:
        draw.text((200, 20), "Lovey-Dovey Demo", fill='black')
    
    img.save(original_image)
    print(f"✓ 创建原始图像: {original_image}")
    
    # 2. 应用图像滤镜
    print("\n2. 应用图像滤镜...")
    filters = ImageFilters()
    
    filter_results = []
    for filter_type in ['grayscale', 'vintage', 'blur', 'sharpen']:
        output_path = f"filtered_{filter_type}.jpg"
        try:
            filters.apply_filter(original_image, filter_type, output_path)
            filter_results.append(output_path)
            print(f"  ✓ {filter_type} 滤镜: {output_path}")
        except Exception as e:
            print(f"  ✗ {filter_type} 滤镜失败: {e}")
    
    # 3. 生成素描效果
    print("\n3. 生成素描效果...")
    sketch_gen = SketchGenerator()
    
    sketch_results = []
    sketch_methods = [
        ('pencil_sketch', '铅笔素描'),
        ('colored_pencil_sketch', '彩色铅笔素描'),
        ('cartoon_sketch', '卡通素描')
    ]
    
    for method_name, description in sketch_methods:
        output_path = f"sketch_{method_name}.jpg"
        try:
            method = getattr(sketch_gen, method_name)
            method(original_image, output_path)
            sketch_results.append(output_path)
            print(f"  ✓ {description}: {output_path}")
        except Exception as e:
            print(f"  ✗ {description} 失败: {e}")
    
    # 4. 生成二维码
    print("\n4. 生成二维码...")
    qr_gen = QRCodeGenerator()
    
    qr_results = []
    qr_data = "Lovey-Dovey - 一个强大的Python图像处理库"
    
    # 基础二维码
    basic_qr = "basic_qr.png"
    try:
        qr_gen.generate_basic_qr(qr_data, basic_qr)
        qr_results.append(basic_qr)
        print(f"  ✓ 基础二维码: {basic_qr}")
    except Exception as e:
        print(f"  ✗ 基础二维码失败: {e}")
    
    # 自定义颜色二维码
    custom_qr = "custom_qr.png"
    try:
        qr_gen.generate_custom_qr(qr_data, custom_qr, 
                                 fill_color="#FF1493", back_color="#FFE4E1")
        qr_results.append(custom_qr)
        print(f"  ✓ 自定义颜色二维码: {custom_qr}")
    except Exception as e:
        print(f"  ✗ 自定义颜色二维码失败: {e}")
    
    # 5. 创建Logo并生成带Logo的二维码
    print("\n5. 创建Logo并生成带Logo的二维码...")
    logo_path = "lovey_dovey_logo.png"
    try:
        # 创建简单的Logo
        logo = Image.new('RGB', (60, 60), color='white')
        logo_draw = ImageDraw.Draw(logo)
        logo_draw.ellipse([10, 10, 50, 50], fill='pink', outline='red', width=2)
        logo_draw.text((15, 25), "LD", fill='red')
        logo.save(logo_path)
        
        qr_with_logo = "qr_with_logo.png"
        qr_gen.generate_qr_with_logo(qr_data, logo_path, qr_with_logo)
        qr_results.append(qr_with_logo)
        print(f"  ✓ Logo: {logo_path}")
        print(f"  ✓ 带Logo二维码: {qr_with_logo}")
    except Exception as e:
        print(f"  ✗ 带Logo二维码失败: {e}")
    
    # 6. 总结
    print("\n" + "=" * 50)
    print("演示完成！生成的文件:")
    print(f"原始图像: {original_image}")
    print(f"滤镜效果: {len(filter_results)} 个文件")
    print(f"素描效果: {len(sketch_results)} 个文件")
    print(f"二维码: {len(qr_results)} 个文件")
    
    total_files = 1 + len(filter_results) + len(sketch_results) + len(qr_results)
    print(f"总共生成: {total_files} 个文件")
    
    # 清理Logo文件
    if os.path.exists(logo_path):
        os.remove(logo_path)
        print(f"\n清理临时Logo: {logo_path}")
    
    print("\n感谢使用 Lovey-Dovey! 🎨")

if __name__ == "__main__":
    main()