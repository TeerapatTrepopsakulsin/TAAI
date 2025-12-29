from supabase import Client
from typing import Dict, Optional
import os
import tempfile
import logging
from pathlib import Path

# OCR imports
import pytesseract
from pdf2image import convert_from_path
from PIL import Image
import requests

logger = logging.getLogger(__name__)


async def extract_text_from_submission(supabase: Client, submission: Dict) -> str:
    """Extract text from submission using OCR (Tesseract) for PDFs and images.

    Process:
    1. Check if extracted_text is already stored; return it if present.
    2. If file_url or file_path exists, download/locate the file.
    3. Detect file type (PDF or image).
    4. Extract text using pdf2image + pytesseract (PDF) or pytesseract directly (image).
    5. Return extracted text or a fallback placeholder.

    Requirements: pytesseract (which wraps Tesseract binary), pdf2image, Pillow.
    """
    if not submission:
        return ""

    # If the submission already has extracted_text, return it
    extracted = submission.get("extracted_text")
    if extracted and extracted.strip():
        return extracted

    # Try to get the file URL or path
    file_url = submission.get("file_url")
    file_path = submission.get("file_path")

    if not file_url and not file_path:
        logger.warning(f"No file_url or file_path for submission {submission.get('id')}")
        return "[No file provided]"

    # Attempt OCR extraction
    try:
        if file_url:
            text = await _extract_from_url(file_url)
        elif file_path:
            text = await _extract_from_file(file_path)
        else:
            text = "[Could not locate file]"

        return text if text.strip() else "[No text could be extracted]"
    except Exception as e:
        logger.error(f"OCR extraction failed for submission {submission.get('id')}: {e}")
        return f"[OCR error: {str(e)}]"


async def _extract_from_url(file_url: str) -> str:
    """Download file from URL and extract text."""
    with tempfile.TemporaryDirectory() as tmpdir:
        tmpfile = os.path.join(tmpdir, "temp_file")
        try:
            # Download file
            resp = requests.get(file_url, timeout=30)
            resp.raise_for_status()
            with open(tmpfile, "wb") as f:
                f.write(resp.content)
            return await _extract_from_file(tmpfile)
        except Exception as e:
            logger.error(f"Failed to download from URL {file_url}: {e}")
            raise


async def _extract_from_file(file_path: str) -> str:
    """Extract text from a local file (PDF or image)."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    file_ext = Path(file_path).suffix.lower()

    if file_ext == ".pdf":
        return await _ocr_pdf(file_path)
    elif file_ext in [".png", ".jpg", ".jpeg", ".bmp", ".tiff"]:
        return await _ocr_image(file_path)
    else:
        raise ValueError(f"Unsupported file type: {file_ext}")


async def _ocr_pdf(pdf_path: str) -> str:
    """Extract text from PDF using pdf2image + Tesseract OCR."""
    try:
        # Convert PDF pages to images
        images = convert_from_path(pdf_path, dpi=200)
        all_text = []

        for page_num, image in enumerate(images, 1):
            try:
                # Extract text from image using Tesseract
                text = pytesseract.image_to_string(image)
                all_text.append(text)
            except Exception as e:
                logger.warning(f"Failed to OCR PDF page {page_num}: {e}")
                all_text.append(f"[Error on page {page_num}]")

        return "\n---PAGE BREAK---\n".join(all_text)
    except Exception as e:
        logger.error(f"PDF extraction failed: {e}")
        raise


async def _ocr_image(image_path: str) -> str:
    """Extract text from image using Tesseract OCR."""
    try:
        img = Image.open(image_path)
        text = pytesseract.image_to_string(img)
        return text
    except Exception as e:
        logger.error(f"Image OCR failed: {e}")
        raise
