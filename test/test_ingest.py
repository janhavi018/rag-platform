from app.ingestion import load_and_split_pdf, store_embeddings
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

pdf_path = os.path.join(BASE_DIR, "data", "Tale of two cities.pdf")

chunks = load_and_split_pdf(pdf_path)

print(len(chunks))
store_embeddings(chunks)

print("Ingestion complete.")
