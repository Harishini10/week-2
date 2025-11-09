import cv2
import os

def preprocess_images(dataset_path, processed_folder):
    os.makedirs(processed_folder, exist_ok=True)
    processed_images = []

    print("\n🔧 Step 1: Preprocessing images...\n")

    for img_name in os.listdir(dataset_path):
        if img_name.lower().endswith(('.png', '.jpg', '.jpeg')):
            img_path = os.path.join(dataset_path, img_name)
            img = cv2.imread(img_path)

            if img is None:
                print(f"❌ Could not load {img_name}")
                continue

            # Convert to grayscale
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

            # Apply bilateral filter and adaptive thresholding
            gray = cv2.bilateralFilter(gray, 11, 17, 17)
            thresh = cv2.adaptiveThreshold(
                gray, 255,
                cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                cv2.THRESH_BINARY, 11, 2
            )

            # Save processed image
            processed_path = os.path.join(processed_folder, img_name)
            cv2.imwrite(processed_path, thresh)
            processed_images.append(processed_path)

            print(f"✅ Processed: {img_name}")

    print(f"\n✅ All images saved in: {processed_folder}\n")
    return processed_images
