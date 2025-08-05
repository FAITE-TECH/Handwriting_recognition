# Handwriting Recognition Module for POS System

This module performs handwritten text recognition from image files using Tesseract OCR and improves accuracy with Gemini AI for grammar and spelling correction.

## Features

- Extract text from handwritten note images
- Preprocess images for better OCR accuracy
- Use Gemini API to correct OCR errors and improve readability
- Command-line interface for interactive image input
- Save corrected text to an output file

## Requirements

- Python 3.8+
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) installed and added to system PATH  
  - Windows users: Recommended [UB Mannheim Tesseract installer](https://github.com/UB-Mannheim/tesseract/wiki)
- Gemini API key

## Installation

1. Clone this repository or copy the files:
   - `main.py`
   - `ocr_utils.py`
   - `gemini_utils.py`
   - `.env` (create this file)

2. Install required Python packages

    ```bash
        pip install pytesseract opencv-python Pillow python-dotenv google-generativeai
    ```


3. Create a .env file in the root directory with your Gemini API key.
    GEMINI_API_KEY=your_gemini_api_key_here

4. Verify Tesseract installation by running:

    ```bash
        tesseract --version
    ```
## Usage

Run the module
```bash
python main.py
```
