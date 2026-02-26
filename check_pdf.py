from pypdf import PdfReader
import os

pdf_path = r"C:\Users\jurquia\Documents\RECLAMO[R].pdf" # Wait, I need to check the path in docs/
docs_dir = r"C:\Users\jurquia\.gemini\antigravity\scratch\local-ai-chatbot\docs"
pdf_file = os.path.join(docs_dir, "RECLAMO[R].pdf")

if os.path.exists(pdf_file):
    reader = PdfReader(pdf_file)
    print(f"Número de páginas: {len(reader.pages)}")
    text = reader.pages[0].extract_text()
    print("\n--- Contenido de la primera página ---")
    print(text[:1000])
else:
    print(f"File not found: {pdf_file}")
