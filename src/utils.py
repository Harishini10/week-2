import csv

def save_results_to_csv(results, csv_file):
    with open(csv_file, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["Image Name", "Detected Text"])
        for img_name, text in results.items():
            writer.writerow([img_name, text])

    print(f"\n📊 Step 3: Summary of OCR Results")
    for img_name, text in results.items():
        print(f"{img_name} → {text}")

    print(f"\n✅ Results saved to {csv_file}")
