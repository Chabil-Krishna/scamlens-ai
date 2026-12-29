import joblib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

model = joblib.load(
    ROOT / "models" / "spam_classifier.joblib"
)

def predict_message(message):

    if not message.strip():
        raise ValueError("Message cannot be empty.")

    prediction = int(model.predict([message])[0])
    probability = float(model.predict_proba([message])[0][1])

    return {
        "prediction": "Suspicious" if prediction == 1 else "Likely Legitimate",
        "spam_score": round(probability * 100, 2)
    }


if __name__ == "__main__":

    print("=" * 45)
    print("         SCAMLENS AI - TEXT SCANNER")
    print("=" * 45)

    while True:

        message = input("\nEnter a message (or exit): ")

        if message.lower().strip() == "exit":
            break

        if not message.strip():
            print("Please enter a valid message.")
            continue

        result = predict_message(message)

        print("\nPrediction:", result["prediction"])
        print("Spam Score:", result["spam_score"], "/ 100")