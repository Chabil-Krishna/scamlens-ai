import json
import joblib
import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from pathlib import Path
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    ConfusionMatrixDisplay
)

ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT / "models"
DOCS_DIR = ROOT / "docs"

MODEL_DIR.mkdir(exist_ok=True)
DOCS_DIR.mkdir(exist_ok=True)

data = pd.read_csv(
    ROOT / "data" / "raw" / "SMSSpamCollection",
    sep="\t",
    names=["label", "message"],
    header=None,
    quoting=3
)

print("Original dataset size:", len(data))

data = data.dropna()
data["message"] = data["message"].str.strip()
data = data.drop_duplicates(subset=["message"])
data["label"] = data["label"].map({"ham": 0, "spam": 1})

print("Cleaned dataset size:", len(data))
print("\nClass distribution:")
print(data["label"].value_counts())

X = data["message"]
y = data["label"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

models = {
    "Naive Bayes": MultinomialNB(alpha=0.5),

    "Logistic Regression": LogisticRegression(
        max_iter=1000,
        class_weight="balanced",
        random_state=42
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1
    )
}

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

results = {}
pipelines = {}

best_score = -1
best_name = None

for name, classifier in models.items():

    print(f"\nTraining {name}...")

    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(
            lowercase=True,
            ngram_range=(1, 2),
            sublinear_tf=True,
            max_features=15000
        )),
        ("classifier", classifier)
    ])

    scores = cross_val_score(
        pipeline,
        X_train,
        y_train,
        cv=cv,
        scoring="f1"
    )

    mean_score = float(scores.mean())

    results[name] = {
        "cv_f1": mean_score
    }

    pipelines[name] = pipeline

    print(f"Cross-validation F1: {mean_score:.4f}")

    if mean_score > best_score:
        best_score = mean_score
        best_name = name

best_model = pipelines[best_name]
best_model.fit(X_train, y_train)

predictions = best_model.predict(X_test)

metrics = {
    "accuracy": float(accuracy_score(y_test, predictions)),
    "precision": float(precision_score(y_test, predictions)),
    "recall": float(recall_score(y_test, predictions)),
    "f1_score": float(f1_score(y_test, predictions))
}

print("\n" + "=" * 50)
print("BEST MODEL:", best_name)
print("=" * 50)

for metric, value in metrics.items():
    print(f"{metric}: {value:.4f}")

print("\nClassification Report:")
print(classification_report(
    y_test,
    predictions,
    target_names=["Legitimate", "Spam"]
))

joblib.dump(
    best_model,
    MODEL_DIR / "spam_classifier.joblib"
)

report = {
    "dataset_size": len(data),
    "training_samples": len(X_train),
    "testing_samples": len(X_test),
    "best_model": best_name,
    "model_comparison": results,
    "test_metrics": metrics
}

with open(DOCS_DIR / "metrics.json", "w") as file:
    json.dump(report, file, indent=4)

plt.figure(figsize=(8, 5))

names = list(results.keys())
scores = [results[name]["cv_f1"] for name in names]

bars = plt.bar(
    names,
    scores,
    color=["#22c55e", "#3b82f6", "#a855f7"]
)

plt.ylim(0, 1.05)
plt.ylabel("Cross-validation F1 Score")
plt.title("ScamLens AI - Model Comparison")

for bar, score in zip(bars, scores):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        score + 0.02,
        f"{score:.3f}",
        ha="center"
    )

plt.tight_layout()
plt.savefig(DOCS_DIR / "model_comparison.png", dpi=150)
plt.close()

ConfusionMatrixDisplay.from_predictions(
    y_test,
    predictions,
    display_labels=["Legitimate", "Spam"],
    cmap="Blues"
)

plt.title("ScamLens AI - Confusion Matrix")
plt.tight_layout()
plt.savefig(DOCS_DIR / "confusion_matrix.png", dpi=150)
plt.close()

print("\nModel saved successfully!")
print("Evaluation metrics and graphs saved in docs/")