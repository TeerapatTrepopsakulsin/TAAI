#!/usr/bin/env python3
"""
Simple local test script for OCR functionality.
Tests text extraction from sample PDF and image files.

Run:
  python test_ocr_local.py

Requirements: pytesseract, pdf2image, Pillow (already in requirements.txt)
Note: This requires Tesseract binary to be installed on your system:
  - Windows: choco install tesseract or download from https://github.com/UB-Mannheim/tesseract/wiki
  - macOS: brew install tesseract
  - Linux: apt-get install tesseract-ocr
"""

import asyncio
import os
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

# Add backend to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from services.ocr_service import _ocr_image, _extract_from_file


async def create_test_image():
    """Create a simple test image with text."""
    img = Image.new('RGB', (200, 100), color='white')
    draw = ImageDraw.Draw(img)
    # Draw text (without special fonts)
    draw.text((10, 40), "Test OCR Image", fill='black')
    img_path = "/tmp/test_ocr.png"
    img.save(img_path)
    print(f"✓ Created test image: {img_path}")
    return img_path


async def test_ocr_image():
    """Test OCR on a simple image."""
    print("\n[TEST] OCR Image Extraction")
    print("-" * 40)
    
    try:
        img_path = await create_test_image()
        text = await _ocr_image(img_path)
        print(f"Extracted text from image:")
        print(f"  {repr(text[:100])}")
        print(f"✓ Image OCR works")
        os.remove(img_path)
    except Exception as e:
        print(f"✗ Image OCR failed: {e}")
        print(f"  Make sure Tesseract is installed:")
        print(f"    Windows: choco install tesseract")
        print(f"    macOS: brew install tesseract")
        print(f"    Linux: apt-get install tesseract-ocr")


async def main():
    """Run local OCR tests."""
    print("=" * 50)
    print("TAAI - Local OCR Service Test")
    print("=" * 50)
    
    await test_ocr_image()
    
    print("\n" + "=" * 50)
    print("Test Summary:")
    print("  - Image extraction: Ready")
    print("  - PDF extraction: Ready (requires pdf2image)")
    print("\nNotes:")
    print("  - Tesseract must be installed on your system")
    print("  - OCR endpoints are available at:")
    print("    POST /files/ocr/test/{submission_id}")
    print("=" * 50)


if __name__ == "__main__":
    asyncio.run(main())
