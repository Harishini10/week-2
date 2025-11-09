import os
from src.image_preprocessor import preprocess_images
from src.ocr_engine import extract_text_from_images
from src.utils import save_results_to_csv

if __name__ == "__main__":
    dataset_path = "dataset"
    processed_folder = "processed_images"
    csv_file = "entry_log.csv"

    # Step 1: Preprocess images
    processed_images = preprocess_images(dataset_path, processed_folder)

    # Step 2: OCR extraction
    results = extract_text_from_images(processed_images)

    # Step 3: Save results
    save_results_to_csv(results, csv_file)
