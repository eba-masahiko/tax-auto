# ocr_compare.py - functions to run OCR via Tesseract and Google Vision
from PIL import Image
import pytesseract

def tesseract_ocr(path):
    try:
        return pytesseract.image_to_string(Image.open(path), lang='jpn')
    except Exception as e:
        return f'Tesseract error: {e}'

def vision_ocr(path):
    try:
        from google.cloud import vision
    except Exception as e:
        return f'Vision client not installed: {e}'
    try:
        client = vision.ImageAnnotatorClient()
        with open(path,'rb') as f:
            content = f.read()
        image = vision.Image(content=content)
        resp = client.document_text_detection(image=image)
        if resp.error.message:
            return f'Vision API error: {resp.error.message}'
        return resp.full_text_annotation.text
    except Exception as e:
        return f'Vision OCR error: {e}'
