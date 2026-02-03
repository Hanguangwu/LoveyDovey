#!/usr/bin/env python3
"""
Lovey-Dovey 命令行接口
提供简单的CLI命令行工具
"""

import argparse
import sys
import os

try:
    from lovey_dovey import ImageFilters, SketchGenerator, QRCodeGenerator
except ImportError:
    print("错误: 无法导入 lovey_dovey 模块")
    print("请先安装: pip install lovey-dovey")
    sys.exit(1)


def apply_filter_command(args):
    """应用图像滤镜"""
    if not os.path.exists(args.input):
        print(f"错误: 输入文件不存在: {args.input}")
        return
    
    filters = ImageFilters()
    output_path = args.output or f"filtered_{args.filter}_{os.path.basename(args.input)}"
    
    try:
        if args.filter == 'blur':
            result = filters.blur(args.input, output_path)
        elif args.filter == 'edge_detection':
            result = filters.edge_detection(args.input, output_path)
        else:
            result = filters.apply_filter(args.input, args.filter, output_path)
        
        print(f"✓ 滤镜应用成功: {output_path}")
    except Exception as e:
        print(f"✗ 滤镜应用失败: {e}")


def sketch_command(args):
    """生成素描效果"""
    if not os.path.exists(args.input):
        print(f"错误: 输入文件不存在: {args.input}")
        return
    
    sketch_gen = SketchGenerator()
    output_path = args.output or f"sketch_{args.type}_{os.path.basename(args.input)}"
    
    try:
        method = getattr(sketch_gen, args.type)
        result = method(args.input, output_path)
        print(f"✓ 素描生成成功: {output_path}")
    except Exception as e:
        print(f"✗ 素描生成失败: {e}")


def qrcode_command(args):
    """生成二维码"""
    qr_gen = QRCodeGenerator()
    output_path = args.output or "qrcode.png"
    
    try:
        if args.logo:
            if not os.path.exists(args.logo):
                print(f"错误: Logo文件不存在: {args.logo}")
                return
            qr_gen.generate_qr_with_logo(args.data, args.logo, output_path)
        elif args.gradient:
            qr_gen.generate_gradient_qr(args.data, output_path, 
                                      start_color=args.start_color, 
                                      end_color=args.end_color)
        elif args.custom_color:
            qr_gen.generate_custom_qr(args.data, output_path,
                                     fill_color=args.fill_color,
                                     back_color=args.back_color)
        else:
            qr_gen.generate_basic_qr(args.data, output_path)
        
        print(f"✓ 二维码生成成功: {output_path}")
    except Exception as e:
        print(f"✗ 二维码生成失败: {e}")


def main():
    parser = argparse.ArgumentParser(
        description="Lovey-Dovey 图像处理命令行工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  # 应用灰度滤镜
  lovey-dovey filter --input image.jpg --filter grayscale --output gray.jpg
  
  # 生成铅笔素描
  lovey-dovey sketch --input photo.jpg --type pencil_sketch --output sketch.jpg
  
  # 生成基础二维码
  lovey-dovey qrcode --data "Hello World" --output qr.png
  
  # 生成渐变二维码
  lovey-dovey qrcode --data "Hello World" --gradient --start-color "#667eea" --end-color "#764ba2"
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='可用命令')
    
    # 滤镜命令
    filter_parser = subparsers.add_parser('filter', help='应用图像滤镜')
    filter_parser.add_argument('--input', '-i', required=True, help='输入图像文件')
    filter_parser.add_argument('--filter', '-f', required=True, 
                              choices=['grayscale', 'vintage', 'emboss', 'blur', 'sharpen', 'edge_detection'],
                              help='滤镜类型')
    filter_parser.add_argument('--output', '-o', help='输出文件路径')
    filter_parser.set_defaults(func=apply_filter_command)
    
    # 素描命令
    sketch_parser = subparsers.add_parser('sketch', help='生成素描效果')
    sketch_parser.add_argument('--input', '-i', required=True, help='输入图像文件')
    sketch_parser.add_argument('--type', '-t', required=True,
                              choices=['pencil_sketch', 'colored_pencil_sketch', 'charcoal_sketch', 'cartoon_sketch'],
                              help='素描类型')
    sketch_parser.add_argument('--output', '-o', help='输出文件路径')
    sketch_parser.set_defaults(func=sketch_command)
    
    # 二维码命令
    qrcode_parser = subparsers.add_parser('qrcode', help='生成二维码')
    qrcode_parser.add_argument('--data', '-d', required=True, help='二维码数据')
    qrcode_parser.add_argument('--output', '-o', help='输出文件路径')
    
    # 二维码选项组
    qr_group = qrcode_parser.add_mutually_exclusive_group()
    qr_group.add_argument('--logo', '-l', help='Logo图片路径')
    qr_group.add_argument('--gradient', '-g', action='store_true', help='生成渐变二维码')
    qr_group.add_argument('--custom-color', '-c', action='store_true', help='生成自定义颜色二维码')
    
    # 渐变二维码参数
    qrcode_parser.add_argument('--start-color', default='#667eea', help='渐变起始颜色')
    qrcode_parser.add_argument('--end-color', default='#764ba2', help='渐变结束颜色')
    
    # 自定义颜色参数
    qrcode_parser.add_argument('--fill-color', default='black', help='二维码前景色')
    qrcode_parser.add_argument('--back-color', default='white', help='二维码背景色')
    
    qrcode_parser.set_defaults(func=qrcode_command)
    
    # 解析参数
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    # 执行命令
    args.func(args)


if __name__ == "__main__":
    main()