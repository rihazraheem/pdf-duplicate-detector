
from sentence_transformers import SentenceTransformer

_MODEL=None
def load_sbert(model_name:str='all-MiniLM-L6-v2'):
  global _MODEL
  if _MODEL is None:
    _MODEL=SentenceTransformer(model_name)
  return _MODEL
