#!/usr/bin/env python3
"""
Lovey-Dovey 二维码生成示例
演示如何使用各种二维码生成效果
"""

from lovey_dovey import QRCodeGenerator
import os

def main():
    # 创建二维码生成器实例
    qr_gen = QRCodeGenerator()
    
    # 测试数据
    test_data = "https://github.com/hanguangwu/lovey-dovey"
    
    print("Lovey-Dovey 二维码生成演示")
    print("=" * 50)
    
    # 1. 基础二维码
    try:
        output_path = "basic_qr.png"
        print(f"\n1. 生成基础二维码...")
        qr_gen.generate_basic_qr(test_data, output_path)
        print(f"✓ 基础二维码完成，保存到: {output_path}")
    except Exception as e:
        print(f"✗ 基础二维码失败: {e}")
    
    # 2. 自定义颜色二维码
    try:
        output_path = "custom_qr.png"
        print(f"\n2. 生成自定义颜色二维码...")
        qr_gen.generate_custom_qr(
            test_data, output_path,
            fill_color="#FF5733",  # 橙红色
            back_color="#FFE5E5"   # 浅粉色
        )
        print(f"✓ 自定义颜色二维码完成，保存到: {output_path}")
    except Exception as e:
        print(f"✗ 自定义颜色二维码失败: {e}")
    
    # 3. 渐变二维码
    try:
        output_path = "gradient_qr.png"
        print(f"\n3. 生成渐变二维码...")
        qr_gen.generate_gradient_qr(
            test_data, output_path,
            start_color="#667eea",  # 紫蓝色
            end_color="#764ba2"     # 紫色
        )
        print(f"✓ 渐变二维码完成，保存到: {output_path}")
    except Exception as e:
        print(f"✗ 渐变二维码失败: {e}")
    
    # 4. 圆角二维码
    try:
        output_path = "rounded_qr.png"
        print(f"\n4. 生成圆角二维码...")
        qr_gen.generate_rounded_qr(test_data, output_path, radius=15)
        print(f"✓ 圆角二维码完成，保存到: {output_path}")
    except Exception as e:
        print(f"✗ 圆角二维码失败: {e}")
    
    # 5. 尝试生成带Logo的二维码（如果有Logo图片）
    logo_path = "logo.png"
    if not os.path.exists(logo_path):
        # 创建一个简单的Logo
        from PIL import Image, ImageDraw
        logo = Image.new('RGB', (100, 100), color='white')
        draw = ImageDraw.Draw(logo)
        # 画一个简单的圆形Logo
        draw.ellipse([20, 20, 80, 80], fill='red', outline='black', width=2)
        logo.save(logo_path)
        print(f"创建测试Logo: {logo_path}")
    
    try:
        output_path = "qr_with_logo.png"
        print(f"\n5. 生成带Logo的二维码...")
        qr_gen.generate_qr_with_logo(test_data, logo_path, output_path)
        print(f"✓ 带Logo二维码完成，保存到: {output_path}")
    except Exception as e:
        print(f"✗ 带Logo二维码失败: {e}")
    
    # 清理临时Logo文件
    if os.path.exists(logo_path) and logo_path == "logo.png":
        os.remove(logo_path)
        print(f"\n清理测试Logo: {logo_path}")
    
    print("\n所有二维码生成演示完成！")
    print("=" * 50)
    print("你可以查看生成的二维码文件来验证效果。")

if __name__ == "__main__":
    main()