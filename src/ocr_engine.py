import pytesseract
import cv2
import os

# Set Tesseract executable path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text_from_images(processed_images):
    results = {}

    print("🔍 Step 2: Extracting text using OCR...\n")

    for img_path in processed_images:
        img_name = img_path.split(os.sep)[-1]
        img = cv2.imread(img_path)

        if img is None:
            results[img_name] = "Image not readable"
            continue

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        custom_config = r'--oem 3 --psm 7'
        text = pytesseract.image_to_string(gray, config=custom_config)
        text = text.strip()

        if not text:
            text = "No text detected"

        results[img_name] = text
        print(f"🧾 {img_name}: {text}")

    return results
