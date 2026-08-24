# This script extracts text from a PDF file and saves it to a text file.

from pdfminer.high_level import extract_text

ruta = r"C:\Users\nitem\BAC Historical\24022026_113625_1671970.pdf"
texto = extract_text(ruta)

salida = r"C:\Users\nitem\BAC Historical\debug_output.txt"
with open(salida, "w", encoding="utf-8") as f:
    f.write(texto)

print("Texto guardado en:", salida)
