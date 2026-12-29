# ScamLens AI

An AI-powered digital scam detection platform designed to
identify suspicious messages, phishing URLs and fraudulent
content.

## Current Features

- Machine learning-based SMS spam classification
- TF-IDF text feature extraction
- Comparison of three classification algorithms
- Automated model selection using cross-validation
- Model evaluation and visualization
- Command-line message scanner

## Technology Stack

Python, Scikit-learn, Pandas, NumPy, Matplotlib

## Getting Started

1. Install dependencies using requirements.txt.
2. Run `python ml/download_data.py`.
3. Run `python ml/train.py`.
4. Run `python ml/predict.py`.

## Dataset

Almeida, T. & Hidalgo, J. (2011).
SMS Spam Collection.
UCI Machine Learning Repository.

https://doi.org/10.24432/C5CC84

Dataset license: CC BY 4.0.

## Limitations

The initial model detects SMS spam patterns.
It is not a definitive fraud verification system.
Predictions may contain false positives and false negatives.

## Project Status

Under active development.