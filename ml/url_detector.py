import re
import ipaddress
from urllib.parse import urlsplit

SHORTENERS = {
    "bit.ly", "tinyurl.com", "t.co",
    "goo.gl", "ow.ly", "is.gd", "cutt.ly"
}

SUSPICIOUS_WORDS = {
    "verify", "login", "update", "secure",
    "password", "banking", "reward", "claim",
    "kyc", "wallet", "bonus", "urgent",
    "account", "refund", "prize"
}

BRANDS = {
    "paypal": ["paypal.com"],
    "google": ["google.com"],
    "amazon": ["amazon.com", "amazon.in"],
    "microsoft": ["microsoft.com", "live.com"],
    "sbi": ["sbi.co.in", "onlinesbi.sbi"],
    "hdfc": ["hdfcbank.com"],
    "phonepe": ["phonepe.com"],
    "paytm": ["paytm.com"]
}


def analyze_url(url):

    url = url.strip()

    if not url:
        raise ValueError("URL cannot be empty.")

    if not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*://", url):
        url = "https://" + url

    parsed = urlsplit(url)
    domain = (parsed.hostname or "").lower().rstrip(".")

    if parsed.scheme not in {"http", "https"} or not domain:
        raise ValueError("Invalid HTTP or HTTPS URL.")

    score = 0
    warnings = []

    def flag(points, reason):
        nonlocal score
        score += points
        warnings.append(reason)

    if parsed.scheme == "http":
        flag(15, "URL explicitly uses unencrypted HTTP.")

    try:
        ipaddress.ip_address(domain)
        flag(25, "Uses an IP address instead of a domain name.")
    except ValueError:
        pass

    if len(url) > 100:
        flag(10, "Unusually long URL.")

    if parsed.username is not None:
        flag(25, "Contains potentially misleading user information.")

    if domain.count(".") > 3:
        flag(15, "Contains multiple subdomains.")

    if domain.count("-") >= 2:
        flag(10, "Contains multiple hyphens in the domain.")

    if domain in SHORTENERS:
        flag(15, "Shortened URL hides the final destination.")

    if any(part.startswith("xn--") for part in domain.split(".")):
        flag(20, "Contains an internationalized domain requiring verification.")

    if re.search(r"%[0-9a-fA-F]{2}", url):
        flag(5, "Contains encoded characters.")

    tokens = set(re.findall(r"[a-z]+", url.lower()))
    matched_words = sorted(tokens & SUSPICIOUS_WORDS)

    if matched_words:
        flag(
            min(len(matched_words) * 5, 20),
            "Sensitive keywords: " + ", ".join(matched_words)
        )

    for brand, official_domains in BRANDS.items():

        is_official = any(
            domain == official or domain.endswith("." + official)
            for official in official_domains
        )

        if brand in domain and not is_official:
            flag(30, f"Possible {brand.title()} brand impersonation.")
            break

    score = min(score, 100)

    if score >= 60:
        risk = "High"
    elif score >= 30:
        risk = "Medium"
    else:
        risk = "Low"

    return {
        "url": url,
        "domain": domain,
        "risk_score": score,
        "risk_level": risk,
        "warnings": warnings or ["No configured URL indicators detected."]
    }


if __name__ == "__main__":

    print("=" * 45)
    print("       SCAMLENS AI - URL SCANNER")
    print("=" * 45)

    while True:

        url = input("\nEnter URL (or exit): ")

        if url.lower().strip() == "exit":
            break

        try:
            result = analyze_url(url)

            print("\nDomain:", result["domain"])
            print("Risk Score:", result["risk_score"], "/ 100")
            print("Risk Level:", result["risk_level"])

            print("\nAnalysis:")

            for warning in result["warnings"]:
                print("-", warning)

        except ValueError as error:
            print("Error:", error)