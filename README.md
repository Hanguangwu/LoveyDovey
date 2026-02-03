# Lovey-Dovey

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![PyPI Version](https://img.shields.io/badge/pypi-1.0.0-orange.svg)](https://pypi.org/project/lovey-dovey/)

一个强大的Python图像处理库，提供图像滤镜、素描效果生成和二维码创建功能。

## 🎨 功能特性

### 图像滤镜 (ImageFilters)
- **灰度滤镜**: 将彩色图像转换为灰度图像
- **怀旧滤镜**: 模拟老照片的复古效果
- **浮雕滤镜**: 创建3D浮雕效果
- **模糊滤镜**: 高斯模糊效果
- **锐化滤镜**: 图像锐化增强
- **边缘检测**: Canny边缘检测算法

### 素描生成 (SketchGenerator)  
- **铅笔素描**: 经典的铅笔素描效果
- **彩色铅笔素描**: 保留色彩的素描效果
- **炭笔素描**: 炭笔风格的素描效果
- **卡通素描**: 卡通风格的图像效果

### 二维码生成 (QRCodeGenerator)
- **基础二维码**: 标准黑白二维码
- **自定义二维码**: 自定义颜色的二维码
- **带Logo二维码**: 在二维码中心添加Logo
- **渐变二维码**: 渐变色彩效果
- **圆角二维码**: 圆角边界的二维码

## 🚀 安装

```bash
pip install lovey-dovey
```

或者从源码安装：

```bash
git clone https://github.com/yourusername/lovey-dovey.git
cd lovey-dovey
pip install -e .
```

## 📖 使用示例

### 图像滤镜示例

```python
from lovey_dovey import ImageFilters

# 创建滤镜实例
filters = ImageFilters()

# 应用灰度滤镜
gray_image = filters.grayscale("input.jpg", "gray_output.jpg")

# 应用怀旧滤镜
vintage_image = filters.vintage("input.jpg", "vintage_output.jpg")

# 应用浮雕滤镜
emboss_image = filters.emboss("input.jpg", "emboss_output.jpg")

# 使用通用滤镜方法
sharpened = filters.apply_filter("input.jpg", "sharpen", "sharpened.jpg")
```

### 素描效果示例

```python
from lovey_dovey import SketchGenerator

# 创建素描生成器实例
sketch = SketchGenerator()

# 生成铅笔素描
pencil = sketch.pencil_sketch("photo.jpg", "pencil_sketch.jpg")

# 生成彩色铅笔素描
colored = sketch.colored_pencil_sketch("photo.jpg", "colored_sketch.jpg")

# 生成炭笔素描
charcoal = sketch.charcoal_sketch("photo.jpg", "charcoal_sketch.jpg")

# 生成卡通效果
cartoon = sketch.cartoon_sketch("photo.jpg", "cartoon.jpg")
```

### 二维码生成示例

```python
from lovey_dovey import QRCodeGenerator

# 创建二维码生成器实例
qr_gen = QRCodeGenerator()

# 生成基础二维码
qr_gen.generate_basic_qr("https://github.com", "basic_qr.png")

# 生成自定义颜色的二维码
qr_gen.generate_custom_qr("Hello World!", "custom_qr.png", 
                         fill_color="#FF5733", back_color="#FFE5E5")

# 生成带Logo的二维码
qr_gen.generate_qr_with_logo("https://example.com", "logo.png", "qr_with_logo.png")

# 生成渐变二维码
qr_gen.generate_gradient_qr("Gradient QR", "gradient_qr.png", 
                           start_color="#667eea", end_color="#764ba2")
```

## 📋 系统要求

- Python 3.8+
- OpenCV (opencv-python)
- Pillow (PIL)
- NumPy
- qrcode

## 🔧 开发安装

```bash
git clone https://github.com/hanguangwu/lovey-dovey.git
cd lovey-dovey
pip install -e ".[dev]"
```

开发依赖包括：
- pytest (测试)
- black (代码格式化)
- flake8 (代码检查)

## 🧪 测试

```bash
pytest tests/
```

## 📚 API 文档

### ImageFilters 类

| 方法 | 参数 | 描述 |
|------|------|------|
| `grayscale()` | image_path, output_path | 灰度滤镜 |
| `vintage()` | image_path, output_path | 怀旧滤镜 |
| `emboss()` | image_path, output_path | 浮雕滤镜 |
| `blur()` | image_path, kernel_size, output_path | 模糊滤镜 |
| `sharpen()` | image_path, output_path | 锐化滤镜 |
| `edge_detection()` | image_path, low_threshold, high_threshold, output_path | 边缘检测 |
| `apply_filter()` | image_path, filter_type, output_path | 通用滤镜方法 |

### SketchGenerator 类

| 方法 | 参数 | 描述 |
|------|------|------|
| `pencil_sketch()` | image_path, output_path, blur_value | 铅笔素描 |
| `colored_pencil_sketch()` | image_path, output_path, blur_value, sigma_s, sigma_r | 彩色铅笔素描 |
| `charcoal_sketch()` | image_path, output_path, intensity | 炭笔素描 |
| `cartoon_sketch()` | image_path, output_path, blur_value, line_size, total_color | 卡通素描 |

### QRCodeGenerator 类

| 方法 | 参数 | 描述 |
|------|------|------|
| `generate_basic_qr()` | data, output_path, box_size, border | 基础二维码 |
| `generate_custom_qr()` | data, output_path, fill_color, back_color, box_size, border | 自定义二维码 |
| `generate_qr_with_logo()` | data, logo_path, output_path, box_size, border | 带Logo二维码 |
| `generate_gradient_qr()` | data, output_path, start_color, end_color, box_size, border | 渐变二维码 |
| `generate_rounded_qr()` | data, output_path, radius, box_size, border | 圆角二维码 |

## 🤝 贡献

欢迎贡献代码！请遵循以下步骤：

1. Fork 这个仓库
2. 创建你的特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交你的修改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启一个 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

## 🙏 致谢

- [OpenCV](https://opencv.org/) - 计算机视觉库
- [Pillow](https://pillow.readthedocs.io/) - Python图像处理库
- [qrcode](https://github.com/lincolnloop/python-qrcode) - QR码生成库

## 📞 联系方式

- 作者: Hanguangwu
- 邮箱: tianhandiguofuxingren@outlook.com
- 项目主页: https://github.com/Hanguangwu/lovey-dovey

## 🔄 更新日志

### v1.0.0
- 初始版本发布
- 实现图像滤镜功能
- 实现素描生成功能
- 实现二维码生成功能

---

如果这个项目对你有帮助，请给它一个 ⭐️！