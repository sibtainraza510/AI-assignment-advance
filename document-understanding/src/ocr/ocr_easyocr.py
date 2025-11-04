# src/ocr/ocr_easyocr.py
import easyocr
from pdf2image import convert_from_path
from pathlib import Path


reader = easyocr.Reader(['en'])


def ocr_image(path: str):
"""Run EasyOCR on a single image and return a list of text blocks with bbox."""
result = reader.readtext(path, detail=1)
# result: list of (bbox, text, confidence)
return result


def ocr_pdf(pdf_path: str, tmp_dir: str = '/tmp'):
images = convert_from_path(pdf_path)
all_results = []
for idx, img in enumerate(images):
img_path = Path(tmp_dir) / f'page_{idx}.png'
img.save(img_path)
res = ocr_image(str(img_path))
all_results.append(res)
return all_results