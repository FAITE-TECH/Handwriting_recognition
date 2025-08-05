# main.py

import os
from ocr_utils import extract_text
from gemini_utils import correct_ocr_text

def main():
    os.makedirs("output", exist_ok=True)

    input_path = input("Please enter the path to the image file: ").strip()

    if not os.path.exists(input_path):
        print(f"❌ Image not found at {input_path}")
        return

    print("🔍 Extracting text via OCR...")
    raw_text = extract_text(input_path)
    print("\n📄 Raw OCR Text:\n", raw_text)

    if not raw_text.strip():
        print("⚠️ No text detected. Try a clearer image.")
        return

    print("\n🤖 Correcting text with Gemini AI...")
    corrected_text = correct_ocr_text(raw_text)
    print("\n✅ Gemini-Corrected Text:\n", corrected_text)

    output_path = "output/extracted_text.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(corrected_text)
    print(f"\n💾 Corrected text saved to: {output_path}")

if __name__ == "__main__":
    main()
