import cv2
import numpy as np


class SketchGenerator:
    def __init__(self):
        pass
    
    def pencil_sketch(self, image_path, output_path=None, blur_value=7):
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError(f"Cannot read image: {image_path}")
        
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        inverted_image = 255 - gray_image
        
        blurred = cv2.GaussianBlur(inverted_image, (blur_value, blur_value), 0)
        
        inverted_blur = 255 - blurred
        
        sketch = cv2.divide(gray_image, inverted_blur, scale=256.0)
        
        if output_path:
            cv2.imwrite(output_path, sketch)
        
        return sketch
    
    def colored_pencil_sketch(self, image_path, output_path=None, blur_value=7, sigma_s=150, sigma_r=0.05):
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError(f"Cannot read image: {image_path}")
        
        sketch_gray, sketch_color = cv2.pencilSketch(image, sigma_s=sigma_s, sigma_r=sigma_r, shade_factor=0.05)
        
        if output_path:
            cv2.imwrite(output_path, sketch_color)
        
        return sketch_color
    
    def charcoal_sketch(self, image_path, output_path=None, intensity=10):
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError(f"Cannot read image: {image_path}")
        
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        blurred = cv2.GaussianBlur(gray, (21, 21), 0)
        
        edges = cv2.adaptiveThreshold(blurred, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, intensity)
        
        if output_path:
            cv2.imwrite(output_path, edges)
        
        return edges
    
    def cartoon_sketch(self, image_path, output_path=None, blur_value=7, line_size=7, total_color=8):
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError(f"Cannot read image: {image_path}")
        
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        gray_blur = cv2.medianBlur(gray, blur_value)
        edges = cv2.adaptiveThreshold(gray_blur, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, line_size, total_color)
        
        color = cv2.bilateralFilter(image, blur_value, 300, 300)
        
        cartoon = cv2.bitwise_and(color, color, mask=edges)
        
        if output_path:
            cv2.imwrite(output_path, cartoon)
        
        return cartoon