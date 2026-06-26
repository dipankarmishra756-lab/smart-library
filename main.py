import subprocess
import sys

while True:

    print("\n==============================")
    print(" SMART LIBRARY ASSISTANT ")
    print("==============================")
    print("1. Scan Book Cover (OCR)")
    print("2. Ask Questions from PDFs (RAG)")
    print("3. Predict Book Demand (ML)")
    print("4. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        subprocess.run([sys.executable, "ocr.py"])

    elif choice == "2":
        subprocess.run([sys.executable, "rag.py"])

    elif choice == "3":
        subprocess.run([sys.executable, "ml_model.py"])

    elif choice == "4":
        print("\nThank you for using Smart Library Assistant.")
        break

    else:
        print("Invalid Choice!")