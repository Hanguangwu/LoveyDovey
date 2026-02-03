import cv2
import numpy as np


class ImageFilters:
    def __init__(self):
        pass
    
    def grayscale(self, image_path, output_path=None):
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError(f"Cannot read image: {image_path}")
        
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        if output_path:
            cv2.imwrite(output_path, gray_image)
        
        return gray_image
    
    def vintage(self, image_path, output_path=None):
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError(f"Cannot read image: {image_path}")
        
        b, g, r = cv2.split(image)
        
        r_new = np.clip(r * 0.393 + g * 0.769 + b * 0.189, 0, 255).astype(np.uint8)
        g_new = np.clip(r * 0.349 + g * 0.686 + b * 0.168, 0, 255).astype(np.uint8)
        b_new = np.clip(r * 0.272 + g * 0.534 + b * 0.131, 0, 255).astype(np.uint8)
        
        vintage_image = cv2.merge((b_new, g_new, r_new))
        
        if output_path:
            cv2.imwrite(output_path, vintage_image)
        
        return vintage_image
    
    def emboss(self, image_path, output_path=None):
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError(f"Cannot read image: {image_path}")
        
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        
        kernel = np.array([[-2, -1, 0],
                          [-1,  1, 1],
                          [ 0,  1, 2]])
        
        emboss_image = cv2.filter2D(gray_image, -1, kernel)
        
        if output_path:
            cv2.imwrite(output_path, emboss_image)
        
        return emboss_image
    
    def blur(self, image_path, kernel_size=(15, 15), output_path=None):
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError(f"Cannot read image: {image_path}")
        
        blurred_image = cv2.GaussianBlur(image, kernel_size, 0)
        
        if output_path:
            cv2.imwrite(output_path, blurred_image)
        
        return blurred_image
    
    def sharpen(self, image_path, output_path=None):
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError(f"Cannot read image: {image_path}")
        
        sharpen_kernel = np.array([[0, -1, 0],
                                  [-1, 5, -1],
                                  [0, -1, 0]])
        
        sharpened_image = cv2.filter2D(image, -1, sharpen_kernel)
        
        if output_path:
            cv2.imwrite(output_path, sharpened_image)
        
        return sharpened_image
    
    def edge_detection(self, image_path, low_threshold=100, high_threshold=200, output_path=None):
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError(f"Cannot read image: {image_path}")
        
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray_image, low_threshold, high_threshold)
        
        if output_path:
            cv2.imwrite(output_path, edges)
        
        return edges
    
    def apply_filter(self, image_path, filter_type, output_path=None, **kwargs):
        filter_methods = {
            'grayscale': self.grayscale,
            'vintage': self.vintage,
            'emboss': self.emboss,
            'blur': self.blur,
            'sharpen': self.sharpen,
            'edge_detection': self.edge_detection
        }
        
        if filter_type not in filter_methods:
            raise ValueError(f"Unsupported filter type: {filter_type}")
        
        return filter_methods[filter_type](image_path, output_path, **kwargs)