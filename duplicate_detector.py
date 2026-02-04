
import os
import csv
import hashlib
from extract_text import extract_pdf
from models import load_sbert
from similarity import tf_idf_similarity, sbert_similarity

PDF_DIR = "pdfs"
OUTPUT_CSV = "duplicate_results.csv"

def file_hash(path):
    h=hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

def classify(sbert, tfidf):
  if sbert>=0.92 and tfidf>=0.85:
    return "duplicate"
  if sbert>=0.88 and 0.60<=tfidf<0.85:
    return "version may have changed"
  if sbert<0.60 and tfidf<0.5:
    return "different"
  return "needs review"

def run():
  if not os.path.exists(PDF_DIR):
    print(f"Error: Directory '{PDF_DIR}' not found.")
    return
  
  files=[f for f in os.listdir(PDF_DIR) if f.endswith(".pdf")]
  if not files:
    print("No PDF files found in the directory.")
    return
  texts=[]
  hashes=[]
  print(f"Extracting text from {len(files)} files...")

  for file in files:
    path=os.path.join(PDF_DIR, file)
    hashes.append(file_hash(path))
    page_chunks=extract_pdf(path)
    texts.append(" ".join(page_chunks))

  print("Calculating similarities")
  tfidf_sim_matrix=tf_idf_similarity(texts)
  model = load_sbert()
  sbert_sim_matrix=sbert_similarity(texts, model)

  results=[]
  for i in range(len(files)):
    for j in range(i+1, len(files)):
      if hashes[i]==hashes[j]:
        results.append([files[i], files[j], 1.0, 1.0, "exact_duplicate"])
        continue
      sbert_score=sbert_sim_matrix[i][j]
      tfidf_score=tfidf_sim_matrix[i][j]

      label=classify(sbert_score, tfidf_score)
      results.append([files[i], files[j], round(float(sbert_score), 3), round(float(tfidf_score),3), label])

  with open(OUTPUT_CSV, 'w', newline='') as f:
    writer=csv.writer(f)
    writer.writerow(["document_1", "document_2", "sbert_score", "tfidf_score", "classification"])
    writer.writerows(results)

  print(f"Results saved to {OUTPUT_CSV}")


if __name__ == "__main__":
    run()
