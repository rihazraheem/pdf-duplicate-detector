import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def tf_idf_similarity(docs:list):
  vectorizer=TfidfVectorizer(stop_words='english', max_df=0.9)
  tfidf_matrix=vectorizer.fit_transform(docs)
  return cosine_similarity(tfidf_matrix)

def sbert_similarity(docs:list, model):
  embeddings=model.encode(docs, convert_to_numpy=True)
  return cosine_similarity(embeddings)
