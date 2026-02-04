
import re
import fitz

def clean_text(text:str):
  text=re.sub(r'\s+',' ',text)
  return text.lower().strip()

def extract_pdf(path:str):
  docs=fitz.open(path)
  pages=[]
  for page in docs:
    text=page.get_text()
    if text and len(text.strip())>200:
      pages.append(clean_text(text))

  if len(pages)>4:
    important_pages=pages[:2]+pages[-2:]
    return important_pages

  return pages

