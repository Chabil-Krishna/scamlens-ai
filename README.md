
# 🛡️ ScamLens AI

### AI-Powered Scam Detection and Cybersecurity Platform

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel)
![Render](https://img.shields.io/badge/Render-46E3B7?style=for-the-badge&logo=render&logoColor=black)

![Accuracy](https://img.shields.io/badge/Accuracy-98.06%25-success)
![F1 Score](https://img.shields.io/badge/F1--Score-92.37%25-success)
![Tests](https://img.shields.io/badge/Local%20Tests-9%20Passed-brightgreen)

## 🌐 Live Demo

- **Live Application:** https://scamlens-ai-rose.vercel.app/
- **Backend API:** https://scamlens-ai-pj07.onrender.com/
- **API Documentation:** https://scamlens-ai-pj07.onrender.com/docs

> The backend is hosted on Render's free tier. The first request after inactivity may take 50 seconds or longer.

## 📌 Project Overview

ScamLens AI is a full-stack cybersecurity application designed to help users identify potentially fraudulent messages, phishing URLs and suspicious screenshots.

The platform combines machine learning, rule-based threat detection, URL analysis and Optical Character Recognition (OCR) to generate risk assessments and explain suspicious patterns.

Unlike traditional spam classifiers that only provide a binary prediction, ScamLens AI provides risk scores and understandable warning signs to help users make informed decisions.

## 🎯 Problem Statement

Digital scams, phishing attacks, fraudulent banking messages and social engineering attempts are increasingly common.

Many users struggle to distinguish legitimate communication from malicious messages.

ScamLens AI addresses this problem by providing an accessible platform for analyzing suspicious digital content before users interact with it.

## ✨ Key Features

### Text Scam Detection
- Machine learning-based spam classification.
- Rule-based detection of suspicious patterns.
- Risk scoring and classification.
- Detection of urgency, OTP requests and account suspension threats.
- Explainable warning signs.

### URL Analysis
- Identification of suspicious URL patterns.
- Detection of potential phishing indicators.
- URL-based risk assessment.

### Screenshot OCR Scanner
- Extracts text from uploaded screenshots.
- Analyzes extracted text for scam indicators.
- Supports image-based scam detection.

### Analytics Dashboard
- Machine learning performance visualization.
- Model comparison.
- Accuracy, precision, recall and F1-score metrics.

### Additional Features
- Responsive cybersecurity-themed interface.
- REST API integration.
- Interactive API documentation.
- Automated backend testing.
- Docker-based backend deployment.

## 📸 Application Screenshots

### Homepage

![Homepage](docs/screenshots/homepage.png)

### Text Scam Scanner

![Text Scanner](docs/screenshots/text-scanner.png)

### URL Scanner

![URL Scanner](docs/screenshots/url-scanner.png)

### Screenshot OCR Scanner

![OCR Scanner](docs/screenshots/ocr-scanner.png)

### Analytics Dashboard

![Analytics](docs/screenshots/analytics.png)

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User] --> B[React Frontend]
    B --> C[FastAPI Backend]
    C --> D[Text Scanner]
    C --> E[URL Scanner]
    C --> F[Screenshot Scanner]
    F --> G[Tesseract OCR]
    G --> D
    D --> H[ML Classifier]
    D --> I[Rule-Based Detection]
    E --> J[URL Analysis]
    H --> K[Risk Assessment]
    I --> K
    J --> K
    K --> L[Risk Score and Warning Signs]
    L --> B
```

## 🧠 Machine Learning

Three machine learning algorithms were evaluated to identify the most effective model for spam classification:

- Naive Bayes
- Logistic Regression
- Random Forest

Logistic Regression was selected because it achieved the highest cross-validation F1-score among the evaluated models.

### Dataset

The project uses the SMS Spam Collection dataset.

| Parameter | Value |
|---|---:|
| Processed dataset size | 5,160 |
| Training samples | 4,128 |
| Testing samples | 1,032 |
| Training split | 80% |
| Testing split | 20% |
| Selected model | Logistic Regression |

### Model Comparison

| Model | Cross-validation F1-score |
|---|---:|
| Naive Bayes | 85.36% |
| Logistic Regression | 92.92% |
| Random Forest | 87.44% |

![Model Comparison](docs/model_comparison.png)

### Test Dataset Performance

| Metric | Score |
|---|---:|
| Accuracy | 98.06% |
| Precision | 90.30% |
| Recall | 94.53% |
| F1-score | 92.37% |

### Confusion Matrix

![Confusion Matrix](docs/confusion_matrix.png)

These results represent the performance of the machine learning text classifier on the held-out test dataset.

## ⚙️ Technology Stack

| Component | Technology |
|---|---|
| Frontend | React, Vite |
| Backend | Python, FastAPI |
| Machine Learning | Scikit-learn |
| OCR | Tesseract OCR |
| Visualization | Recharts |
| Model Serialization | Joblib |
| Testing | Pytest |
| Containerization | Docker |
| Frontend Hosting | Vercel |
| Backend Hosting | Render |
| Version Control | Git, GitHub |

## 🔄 How It Works

1. The user submits text, a URL or a screenshot.
2. The frontend sends the input to the FastAPI backend.
3. Screenshot inputs are processed using OCR.
4. Relevant machine learning and rule-based analysis is performed.
5. Suspicious patterns are identified.
6. A risk score and warning signs are generated.
7. The results are displayed in the frontend.

## 📂 Key Project Structure

```text
scamlens-ai/
├── backend/
│   └── main.py
├── frontend/
├── ml/
│   ├── predict.py
│   └── ocr_detector.py
├── models/
│   └── spam_classifier.joblib
├── data/
│   └── raw/
├── docs/
│   ├── screenshots/
│   ├── metrics.json
│   ├── confusion_matrix.png
│   └── model_comparison.png
├── Dockerfile
├── render.yaml
├── .gitignore
└── README.md
```

## 🚀 Local Installation

### Clone the repository

```bash
git clone https://github.com/Chabil-Krishna/scamlens-ai.git
cd scamlens-ai
```

### Backend Setup Using Docker

```bash
docker build -t scamlens-ai .
docker run --rm -p 8000:8000 -e PORT=8000 -e FRONTEND_URL=http://localhost:5173 scamlens-ai
```

API documentation:

http://localhost:8000/docs

### Frontend Setup

Open a separate terminal.

```bash
cd frontend
npm install
```

Create a `.env` file inside the frontend directory:

```env
VITE_API_URL=http://localhost:8000
```

Start the frontend:

```bash
npm run dev
```

Open:

http://localhost:5173

## 🔌 API Documentation

ScamLens AI uses FastAPI with automatically generated Swagger documentation.

### Text Analysis Example

**Endpoint:** `POST /api/scan/text`

Example input:

```json
{
  "text": "URGENT! Your bank account will be blocked. Update your KYC and share your OTP."
}
```

The application analyzes the input and returns risk assessment information and detected warning signs.

For the complete list of endpoints and request schemas, visit:

https://scamlens-ai-pj07.onrender.com/docs

## 🧪 Testing

Automated backend testing is implemented using Pytest.

```bash
python -m pytest
```

Latest local test results:

- Total tests: 9
- Passed: 9
- Failed: 0

## ☁️ Deployment

The application uses a separated frontend and backend architecture.

- Frontend: Vercel
- Backend: Render
- Backend containerization: Docker
- API communication: REST
- Cross-origin configuration: CORS

## 🔒 Limitations

- The ML classifier is trained primarily on SMS spam data.
- New and sophisticated scams may not always be detected.
- Legitimate messages may occasionally be flagged.
- OCR accuracy depends on image quality.
- URL pattern analysis does not guarantee that a website is safe.
- The reported ML metrics do not measure the accuracy of the complete hybrid detection system.

## 🔮 Future Improvements

- Multilingual scam detection.
- Transformer-based classification.
- Real-time threat intelligence integration.
- Domain reputation analysis.
- Browser extension.
- Mobile application.
- User feedback and continuous model improvement.

## ⚠️ Disclaimer

ScamLens AI is an educational cybersecurity project intended to assist users in identifying potentially suspicious content.

It does not guarantee complete protection against scams or phishing attacks. Users should independently verify suspicious communications and avoid sharing sensitive information.

## 👨‍💻 Developer

**Chabil Krishna**

GitHub: https://github.com/Chabil-Krishna

---

If you find this project useful, consider giving the repository a ⭐.

# 🛡️ ScamLens AI

### AI-Powered Scam Detection and Cybersecurity Platform

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel)
![Render](https://img.shields.io/badge/Render-46E3B7?style=for-the-badge&logo=render&logoColor=black)

![Accuracy](https://img.shields.io/badge/Accuracy-98.06%25-success)
![F1 Score](https://img.shields.io/badge/F1--Score-92.37%25-success)
![Tests](https://img.shields.io/badge/Local%20Tests-9%20Passed-brightgreen)

## 🌐 Live Demo

- **Live Application:** https://scamlens-ai-rose.vercel.app/
- **Backend API:** https://scamlens-ai-pj07.onrender.com/
- **API Documentation:** https://scamlens-ai-pj07.onrender.com/docs

> The backend is hosted on Render's free tier. The first request after inactivity may take 50 seconds or longer.

## 📌 Project Overview

ScamLens AI is a full-stack cybersecurity application designed to help users identify potentially fraudulent messages, phishing URLs and suspicious screenshots.

The platform combines machine learning, rule-based threat detection, URL analysis and Optical Character Recognition (OCR) to generate risk assessments and explain suspicious patterns.

Unlike traditional spam classifiers that only provide a binary prediction, ScamLens AI provides risk scores and understandable warning signs to help users make informed decisions.

## 🎯 Problem Statement

Digital scams, phishing attacks, fraudulent banking messages and social engineering attempts are increasingly common.

Many users struggle to distinguish legitimate communication from malicious messages.

ScamLens AI addresses this problem by providing an accessible platform for analyzing suspicious digital content before users interact with it.

## ✨ Key Features

### Text Scam Detection
- Machine learning-based spam classification.
- Rule-based detection of suspicious patterns.
- Risk scoring and classification.
- Detection of urgency, OTP requests and account suspension threats.
- Explainable warning signs.

### URL Analysis
- Identification of suspicious URL patterns.
- Detection of potential phishing indicators.
- URL-based risk assessment.

### Screenshot OCR Scanner
- Extracts text from uploaded screenshots.
- Analyzes extracted text for scam indicators.
- Supports image-based scam detection.

### Analytics Dashboard
- Machine learning performance visualization.
- Model comparison.
- Accuracy, precision, recall and F1-score metrics.

### Additional Features
- Responsive cybersecurity-themed interface.
- REST API integration.
- Interactive API documentation.
- Automated backend testing.
- Docker-based backend deployment.

## 📸 Application Screenshots

### Homepage

![Homepage](docs/screenshots/homepage.png)

### Text Scam Scanner

![Text Scanner](docs/screenshots/text-scanner.png)

### URL Scanner

![URL Scanner](docs/screenshots/url-scanner.png)

### Screenshot OCR Scanner

![OCR Scanner](docs/screenshots/ocr-scanner.png)

### Analytics Dashboard

![Analytics](docs/screenshots/analytics.png)

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User] --> B[React Frontend]
    B --> C[FastAPI Backend]
    C --> D[Text Scanner]
    C --> E[URL Scanner]
    C --> F[Screenshot Scanner]
    F --> G[Tesseract OCR]
    G --> D
    D --> H[ML Classifier]
    D --> I[Rule-Based Detection]
    E --> J[URL Analysis]
    H --> K[Risk Assessment]
    I --> K
    J --> K
    K --> L[Risk Score and Warning Signs]
    L --> B
```

## 🧠 Machine Learning

Three machine learning algorithms were evaluated to identify the most effective model for spam classification:

- Naive Bayes
- Logistic Regression
- Random Forest

Logistic Regression was selected because it achieved the highest cross-validation F1-score among the evaluated models.

### Dataset

The project uses the SMS Spam Collection dataset.

| Parameter | Value |
|---|---:|
| Processed dataset size | 5,160 |
| Training samples | 4,128 |
| Testing samples | 1,032 |
| Training split | 80% |
| Testing split | 20% |
| Selected model | Logistic Regression |

### Model Comparison

| Model | Cross-validation F1-score |
|---|---:|
| Naive Bayes | 85.36% |
| Logistic Regression | 92.92% |
| Random Forest | 87.44% |

![Model Comparison](docs/model_comparison.png)

### Test Dataset Performance

| Metric | Score |
|---|---:|
| Accuracy | 98.06% |
| Precision | 90.30% |
| Recall | 94.53% |
| F1-score | 92.37% |

### Confusion Matrix

![Confusion Matrix](docs/confusion_matrix.png)

These results represent the performance of the machine learning text classifier on the held-out test dataset.

## ⚙️ Technology Stack

| Component | Technology |
|---|---|
| Frontend | React, Vite |
| Backend | Python, FastAPI |
| Machine Learning | Scikit-learn |
| OCR | Tesseract OCR |
| Visualization | Recharts |
| Model Serialization | Joblib |
| Testing | Pytest |
| Containerization | Docker |
| Frontend Hosting | Vercel |
| Backend Hosting | Render |
| Version Control | Git, GitHub |

## 🔄 How It Works

1. The user submits text, a URL or a screenshot.
2. The frontend sends the input to the FastAPI backend.
3. Screenshot inputs are processed using OCR.
4. Relevant machine learning and rule-based analysis is performed.
5. Suspicious patterns are identified.
6. A risk score and warning signs are generated.
7. The results are displayed in the frontend.

## 📂 Key Project Structure

```text
scamlens-ai/
├── backend/
│   └── main.py
├── frontend/
├── ml/
│   ├── predict.py
│   └── ocr_detector.py
├── models/
│   └── spam_classifier.joblib
├── data/
│   └── raw/
├── docs/
│   ├── screenshots/
│   ├── metrics.json
│   ├── confusion_matrix.png
│   └── model_comparison.png
├── Dockerfile
├── render.yaml
├── .gitignore
└── README.md
```

## 🚀 Local Installation

### Clone the repository

```bash
git clone https://github.com/Chabil-Krishna/scamlens-ai.git
cd scamlens-ai
```

### Backend Setup Using Docker

```bash
docker build -t scamlens-ai .
docker run --rm -p 8000:8000 -e PORT=8000 -e FRONTEND_URL=http://localhost:5173 scamlens-ai
```

API documentation:

http://localhost:8000/docs

### Frontend Setup

Open a separate terminal.

```bash
cd frontend
npm install
```

Create a `.env` file inside the frontend directory:

```env
VITE_API_URL=http://localhost:8000
```

Start the frontend:

```bash
npm run dev
```

Open:

http://localhost:5173

## 🔌 API Documentation

ScamLens AI uses FastAPI with automatically generated Swagger documentation.

### Text Analysis Example

**Endpoint:** `POST /api/scan/text`

Example input:

```json
{
  "text": "URGENT! Your bank account will be blocked. Update your KYC and share your OTP."
}
```

The application analyzes the input and returns risk assessment information and detected warning signs.

For the complete list of endpoints and request schemas, visit:

https://scamlens-ai-pj07.onrender.com/docs

## 🧪 Testing

Automated backend testing is implemented using Pytest.

```bash
python -m pytest
```

Latest local test results:

- Total tests: 9
- Passed: 9
- Failed: 0

## ☁️ Deployment

The application uses a separated frontend and backend architecture.

- Frontend: Vercel
- Backend: Render
- Backend containerization: Docker
- API communication: REST
- Cross-origin configuration: CORS

## 🔒 Limitations

- The ML classifier is trained primarily on SMS spam data.
- New and sophisticated scams may not always be detected.
- Legitimate messages may occasionally be flagged.
- OCR accuracy depends on image quality.
- URL pattern analysis does not guarantee that a website is safe.
- The reported ML metrics do not measure the accuracy of the complete hybrid detection system.

## 🔮 Future Improvements

- Multilingual scam detection.
- Transformer-based classification.
- Real-time threat intelligence integration.
- Domain reputation analysis.
- Browser extension.
- Mobile application.
- User feedback and continuous model improvement.

## ⚠️ Disclaimer

ScamLens AI is an educational cybersecurity project intended to assist users in identifying potentially suspicious content.

It does not guarantee complete protection against scams or phishing attacks. Users should independently verify suspicious communications and avoid sharing sensitive information.

## 👨‍💻 Developer

**Chabil Krishna**

GitHub: https://github.com/Chabil-Krishna

---

If you find this project useful, consider giving the repository a ⭐.
    