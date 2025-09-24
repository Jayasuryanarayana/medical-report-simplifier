import pytesseract
from PIL import Image
from spellchecker import SpellChecker
import re

def ocr_extract(image_file):
    image = Image.open(image_file)
    text = pytesseract.image_to_string(image)
    confidence = estimate_ocr_confidence(text)
    tests_raw = extract_tests_raw(text)
    return {"tests_raw": tests_raw, "confidence": confidence}

def estimate_ocr_confidence(text):
    known_terms = {"hemoglobin", "wbc", "cbc", "g/dl", "/ul"}
    words = set(re.findall(r'\w+', text.lower()))
    return len(words & known_terms) / max(len(words), 1)

def extract_tests_raw(text):
    lines = text.split('\n')
    return [line.strip() for line in lines if re.search(r'\d', line)]