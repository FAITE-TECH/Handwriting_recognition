# gemini_utils.py

import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")

def correct_ocr_text(ocr_text):
    prompt = f"""
    The following text was extracted from a handwritten note using OCR and may contain mistakes. Please correct spelling, grammar, and punctuation without changing the meaning:

    OCR Text:
    \"\"\"{ocr_text}\"\"\"

    Corrected Text:
    """
    response = model.generate_content(prompt)
    return response.text.strip()
