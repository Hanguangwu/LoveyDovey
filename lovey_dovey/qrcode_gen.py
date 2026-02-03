import qrcode
from PIL import Image
import cv2
import numpy as np


class QRCodeGenerator:
    def __init__(self):
        self.qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4,
        )
    
    def generate_basic_qr(self, data, output_path, box_size=10, border=4):
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=box_size,
            border=border,
        )
        
        qr.add_data(data)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        img.save(output_path)
        
        return img
    
    def generate_custom_qr(self, data, output_path, fill_color="black", back_color="white", 
                          box_size=10, border=4):
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=box_size,
            border=border,
        )
        
        qr.add_data(data)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color=fill_color, back_color=back_color)
        img.save(output_path)
        
        return img
    
    def generate_qr_with_logo(self, data, logo_path, output_path, box_size=10, border=4):
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=box_size,
            border=border,
        )
        
        qr.add_data(data)
        qr.make(fit=True)
        
        qr_img = qr.make_image(fill_color="black", back_color="white").convert('RGB')
        
        logo = Image.open(logo_path)
        
        qr_width, qr_height = qr_img.size
        
        logo_size = qr_width // 5
        logo = logo.resize((logo_size, logo_size), Image.LANCZOS)
        
        pos = ((qr_width - logo_size) // 2, (qr_height - logo_size) // 2)
        qr_img.paste(logo, pos)
        
        qr_img.save(output_path)
        
        return qr_img
    
    def generate_gradient_qr(self, data, output_path, start_color="#000000", end_color="#4A90E2", 
                           box_size=10, border=4):
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=box_size,
            border=border,
        )
        
        qr.add_data(data)
        qr.make(fit=True)
        
        qr_img = qr.make_image(fill_color="black", back_color="white").convert('RGB')
        
        def hex_to_rgb(hex_color):
            hex_color = hex_color.lstrip('#')
            return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        
        start_rgb = hex_to_rgb(start_color)
        end_rgb = hex_to_rgb(end_color)
        
        width, height = qr_img.size
        pixels = qr_img.load()
        
        for y in range(height):
            for x in range(width):
                r, g, b = pixels[x, y]
                if (r, g, b) != (255, 255, 255):
                    ratio = x / width
                    gradient_r = int(start_rgb[0] + (end_rgb[0] - start_rgb[0]) * ratio)
                    gradient_g = int(start_rgb[1] + (end_rgb[1] - start_rgb[1]) * ratio)
                    gradient_b = int(start_rgb[2] + (end_rgb[2] - start_rgb[2]) * ratio)
                    pixels[x, y] = (gradient_r, gradient_g, gradient_b)
        
        qr_img.save(output_path)
        
        return qr_img
    
    def generate_rounded_qr(self, data, output_path, radius=10, box_size=10, border=4):
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=box_size,
            border=border,
        )
        
        qr.add_data(data)
        qr.make(fit=True)
        
        qr_img = qr.make_image(fill_color="black", back_color="white").convert('RGB')
        
        width, height = qr_img.size
        pixels = qr_img.load()
        
        mask = Image.new('L', (width, height), 0)
        mask_pixels = mask.load()
        
        for y in range(height):
            for x in range(width):
                distance_from_center = ((x - width/2)**2 + (y - height/2)**2)**0.5
                if distance_from_center > min(width, height)/2 - radius:
                    mask_pixels[x, y] = 255
        
        qr_img.putalpha(mask)
        qr_img.save(output_path)
        
        return qr_img