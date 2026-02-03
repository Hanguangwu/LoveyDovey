import unittest
import tempfile
import os
from PIL import Image
import numpy as np
import sys
import cv2

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from lovey_dovey import ImageFilters, SketchGenerator, QRCodeGenerator


class TestImageFilters(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.test_image = os.path.join(self.temp_dir, "test.jpg")
        
        test_img = Image.new('RGB', (100, 100), color='red')
        test_img.save(self.test_image)
        
        self.filters = ImageFilters()
    
    def test_grayscale(self):
        result = self.filters.grayscale(self.test_image)
        self.assertEqual(len(result.shape), 2)
        
        output_path = os.path.join(self.temp_dir, "gray.jpg")
        self.filters.grayscale(self.test_image, output_path)
        self.assertTrue(os.path.exists(output_path))
    
    def test_vintage(self):
        result = self.filters.vintage(self.test_image)
        self.assertEqual(len(result.shape), 3)
        self.assertEqual(result.shape[2], 3)
    
    def test_emboss(self):
        result = self.filters.emboss(self.test_image)
        self.assertEqual(len(result.shape), 2)
    
    def test_blur(self):
        result = self.filters.blur(self.test_image)
        self.assertEqual(len(result.shape), 3)
        self.assertEqual(result.shape[2], 3)
    
    def test_sharpen(self):
        result = self.filters.sharpen(self.test_image)
        self.assertEqual(len(result.shape), 3)
        self.assertEqual(result.shape[2], 3)
    
    def test_edge_detection(self):
        result = self.filters.edge_detection(self.test_image)
        self.assertEqual(len(result.shape), 2)
    
    def test_apply_filter(self):
        result = self.filters.apply_filter(self.test_image, 'grayscale')
        self.assertEqual(len(result.shape), 2)
        
        with self.assertRaises(ValueError):
            self.filters.apply_filter(self.test_image, 'invalid_filter')
    
    def test_invalid_image_path(self):
        with self.assertRaises(ValueError):
            self.filters.grayscale("nonexistent.jpg")
    
    def tearDown(self):
        import shutil
        shutil.rmtree(self.temp_dir)


class TestSketchGenerator(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.test_image = os.path.join(self.temp_dir, "test.jpg")
        
        test_img = Image.new('RGB', (100, 100), color='blue')
        test_img.save(self.test_image)
        
        self.sketch = SketchGenerator()
    
    def test_pencil_sketch(self):
        result = self.sketch.pencil_sketch(self.test_image)
        self.assertEqual(len(result.shape), 2)
        
        output_path = os.path.join(self.temp_dir, "pencil.jpg")
        self.sketch.pencil_sketch(self.test_image, output_path)
        self.assertTrue(os.path.exists(output_path))
    
    def test_colored_pencil_sketch(self):
        result = self.sketch.colored_pencil_sketch(self.test_image)
        self.assertEqual(len(result.shape), 3)
        self.assertEqual(result.shape[2], 3)
    
    def test_charcoal_sketch(self):
        result = self.sketch.charcoal_sketch(self.test_image)
        self.assertEqual(len(result.shape), 2)
    
    def test_cartoon_sketch(self):
        result = self.sketch.cartoon_sketch(self.test_image)
        self.assertEqual(len(result.shape), 3)
        self.assertEqual(result.shape[2], 3)
    
    def test_invalid_image_path(self):
        with self.assertRaises(ValueError):
            self.sketch.pencil_sketch("nonexistent.jpg")
    
    def tearDown(self):
        import shutil
        shutil.rmtree(self.temp_dir)


class TestQRCodeGenerator(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.qr_gen = QRCodeGenerator()
    
    def test_generate_basic_qr(self):
        output_path = os.path.join(self.temp_dir, "basic_qr.png")
        result = self.qr_gen.generate_basic_qr("Hello World", output_path)
        
        self.assertIsNotNone(result)
        self.assertTrue(os.path.exists(output_path))
        
        img = Image.open(output_path)
        self.assertGreater(img.size[0], 0)
        self.assertGreater(img.size[1], 0)
    
    def test_generate_custom_qr(self):
        output_path = os.path.join(self.temp_dir, "custom_qr.png")
        result = self.qr_gen.generate_custom_qr(
            "Custom QR", output_path, 
            fill_color="red", back_color="yellow"
        )
        
        self.assertIsNotNone(result)
        self.assertTrue(os.path.exists(output_path))
    
    def test_generate_gradient_qr(self):
        output_path = os.path.join(self.temp_dir, "gradient_qr.png")
        result = self.qr_gen.generate_gradient_qr(
            "Gradient", output_path,
            start_color="#000000", end_color="#FFFFFF"
        )
        
        self.assertIsNotNone(result)
        self.assertTrue(os.path.exists(output_path))
    
    def tearDown(self):
        import shutil
        shutil.rmtree(self.temp_dir)


class TestModuleImport(unittest.TestCase):
    def test_imports(self):
        from lovey_dovey import ImageFilters, SketchGenerator, QRCodeGenerator
        self.assertIsNotNone(ImageFilters)
        self.assertIsNotNone(SketchGenerator)
        self.assertIsNotNone(QRCodeGenerator)
    
    def test_version(self):
        from lovey_dovey import __version__
        self.assertIsNotNone(__version__)


if __name__ == '__main__':
    unittest.main()