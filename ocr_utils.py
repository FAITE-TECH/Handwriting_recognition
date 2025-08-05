# ocr_utils.py

import pytesseract
import cv2
from PIL import Image
import os

# Only needed if Tesseract is not in PATH
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def preprocess_image(image_path):
    image = cv2.imread(image_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    # Optional: binarization for handwritten clarity
    _, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
    return thresh

def extract_text(image_path):
    img = preprocess_image(image_path)
    pil_img = Image.fromarray(img)
    text = pytesseract.image_to_string(pil_img, lang='eng')
    return text
