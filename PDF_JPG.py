import os
import fitz 
from tkinter import Tk, filedialog

OUTPUT_FOLDER = "/Users/unlocksummer/Desktop/Ecommerce/Ficha tecnica/JPG"
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

Tk().withdraw()
input_folder = filedialog.askdirectory(title="Selecciona la carpeta con los PDFs")

if not input_folder:
    print("No seleccionaste ninguna carpeta.")
    exit()

for file in os.listdir(input_folder):
    if file.lower().endswith(".pdf"):
        pdf_path = os.path.join(input_folder, file)
        pdf_name = os.path.splitext(file)[0]

        print(f"Procesando: {file}")

        doc = fitz.open(pdf_path)

        for i, page in enumerate(doc, start=1):
            pix = page.get_pixmap(dpi=300)
            output_path = os.path.join(OUTPUT_FOLDER, f"{pdf_name}_{i}.jpg")
            pix.save(output_path)

            print(f"Guardado: {output_path}")

print("Conversión finalizada.")