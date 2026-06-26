import easyocr
import cv2
import os

# OCR Reader
reader = easyocr.Reader(['en'])

# Image Path (cover folder ki image)
image_path = "cover/python cover page.jpeg"

# Check if image exists
if not os.path.exists(image_path):
    print("Image not found:", image_path)
    exit()

# Read image
image = cv2.imread(image_path)

# OCR
results = reader.readtext(image)

print("\n===== OCR Result =====\n")

for result in results:
    print(result[1])
    