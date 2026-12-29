import re

if __package__:
    from .predict import predict_message
    from .url_detector import analyze_url
else:
    from predict import predict_message
    from url_detector import analyze_url

SCAM_PATTERNS = {
    "Artificial urgency": {
        "pattern": r"\b(urgent|immediately|act now|last chance|within 24 hours|expires today)\b",
        "weight": 15
    },
    "Financial reward": {
        "pattern": r"\b(lottery|cash prize|jackpot|won|winner|free money|claim your reward)\b",
        "weight": 15
    },
    "Sensitive information request": {
        "pattern": r"\b(otp|pin|password|cvv|bank details|card details)\b",
        "weight": 20
    },
    "Account suspension threat": {
        "pattern": r"\b(account.{0,30}(blocked|suspended|closed)|account suspension)\b",
        "weight": 20
    },
    "KYC verification request": {
        "pattern": r"\b(kyc|verify your account|update your account)\b",
        "weight": 15
    },
    "Suspicious job offer": {
        "pattern": r"\b(work from home|daily income|guaranteed income|easy money)\b",
        "weight": 10
    },
    "Advance payment request": {
        "pattern": r"\b(joining fee|registration fee|processing fee|advance payment|security deposit)\b",
        "weight": 20
    },
    "Suspicious call to action": {
        "pattern": r"\b(click here|click the link|claim now|register now|download now)\b",
        "weight": 10
    }
}

URL_PATTERN = r"https?://[^\s<>\"']+|www\.[^\s<>\"']+"


def detect_scam(message):

    if not message.strip():
        raise ValueError("Message cannot be empty.")

    ml_result = predict_message(message)

    ml_score = ml_result["spam_score"]
    rule_score = 0
    warnings = []

    for reason, config in SCAM_PATTERNS.items():

        if re.search(
            config["pattern"],
            message,
            re.IGNORECASE
        ):
            rule_score += config["weight"]
            warnings.append(reason)

    rule_score = min(rule_score, 100)

    urls = re.findall(URL_PATTERN, message, re.IGNORECASE)
    url_results = []

    for url in urls:

        try:
            result = analyze_url(url.rstrip(".,!?);"))
            url_results.append(result)
        except ValueError:
            continue

    url_score = max(
        (item["risk_score"] for item in url_results),
        default=0
    )

    combined_score = max(
        ml_score * 0.7 + rule_score * 0.3,
        rule_score,
        url_score
    )

    final_score = round(min(combined_score, 100), 2)

    if final_score >= 60:
        risk = "High"
        recommendation = (
            "Do not click links or share sensitive information. "
            "Verify the sender through official channels."
        )

    elif final_score >= 30:
        risk = "Medium"
        recommendation = (
            "Proceed with caution. Verify the message "
            "before taking any action."
        )

    else:
        risk = "Low"
        recommendation = (
            "Few configured warning signs were detected. "
            "This does not guarantee the message is safe."
        )

    return {
        "message": message,
        "risk_score": final_score,
        "risk_level": risk,
        "ml_spam_score": ml_score,
        "rule_score": rule_score,
        "url_score": url_score,
        "warning_signs": warnings,
        "detected_urls": url_results,
        "recommendation": recommendation
    }


if __name__ == "__main__":

    print("=" * 50)
    print("        SCAMLENS AI - ADVANCED SCANNER")
    print("=" * 50)

    while True:

        message = input("\nEnter message (or exit): ")

        if message.lower().strip() == "exit":
            break

        try:
            result = detect_scam(message)

            print("\nRisk Level:", result["risk_level"])
            print("Risk Score:", result["risk_score"], "/ 100")
            print("ML Spam Score:", result["ml_spam_score"])
            print("Rule Score:", result["rule_score"])
            print("URL Score:", result["url_score"])

            print("\nWarning Signs:")

            for warning in result["warning_signs"]:
                print("-", warning)

            if not result["warning_signs"]:
                print("No configured text warnings detected.")

            for url in result["detected_urls"]:

                print("\nDetected URL:", url["url"])
                print("URL Risk:", url["risk_level"])

                for warning in url["warnings"]:
                    print("-", warning)

            print("\nRecommendation:")
            print(result["recommendation"])

        except ValueError as error:
            print("Error:", error)