
# Document Duplicate Detector

A hybrid similarity tool designed to identify duplicate and near-duplicate PDFs using **Hashing**, **TF-IDF**, and **SBERT**.

## Features
- **Byte-level Hashing**: Instantly catches exact clones.
- **TF-IDF**: Sensitive to changes in specific keywords like names, dates, and IDs.
- **SBERT (Semantic BERT)**: Understands if the meaning/clauses are the same even if rephrased.
- **Sandwich Extraction**: Specifically captures the first and last pages of documents to focus on Parties and Signatures.

## Usage
1. Place your PDFs in a folder named `pdfs/`.
2. Install requirements: `pip install -r requirements.txt`
3. Run the detector: `python duplicate_detector.py`
