import re
from urllib.parse import urlparse


class ThreatDetector:

    PHISHING_KEYWORDS = [
        "verify your account",
        "account suspended",
        "confirm your password",
        "reset your password",
        "unusual login",
        "security alert",
        "update your payment",
        "account locked",
        "verify your identity",
        "login immediately"
    ]

    SPAM_KEYWORDS = [
        "congratulations",
        "you have won",
        "free gift",
        "limited offer",
        "earn money",
        "click here",
        "exclusive deal",
        "claim your prize",
        "buy now",
        "special promotion"
    ]

    URGENCY_KEYWORDS = [
        "urgent",
        "immediately",
        "act now",
        "within 24 hours",
        "final warning",
        "expires today",
        "last chance"
    ]

    CREDENTIAL_KEYWORDS = [
        "password",
        "otp",
        "verification code",
        "credit card",
        "bank details",
        "cvv",
        "pin"
    ]

    def detect(self, email):

        text = email.lower()

        results = {
            "phishing": [],
            "spam": [],
            "urgency": [],
            "credentials": [],
            "urls": []
        }

        for keyword in self.PHISHING_KEYWORDS:
            if keyword in text:
                results["phishing"].append(keyword)

        for keyword in self.SPAM_KEYWORDS:
            if keyword in text:
                results["spam"].append(keyword)

        for keyword in self.URGENCY_KEYWORDS:
            if keyword in text:
                results["urgency"].append(keyword)

        for keyword in self.CREDENTIAL_KEYWORDS:
            if keyword in text:
                results["credentials"].append(keyword)

        urls = re.findall(
            r'https?://[^\s<>"\']+|www\.[^\s<>"\']+',
            email,
            re.IGNORECASE
        )

        for url in urls:

            url = url.rstrip(".,!?;:")

            parsed = urlparse(
                url if "://" in url else "http://" + url
            )

            domain = parsed.hostname or ""

            suspicious = []

            if domain.startswith("xn--"):
                suspicious.append("Punycode domain")

            if re.fullmatch(r"\d+\.\d+\.\d+\.\d+", domain):
                suspicious.append("IP address URL")

            if len(domain) > 35:
                suspicious.append("Unusually long domain")

            if domain.count("-") >= 3:
                suspicious.append("Excessive hyphens")

            results["urls"].append({
                "url": url,
                "domain": domain,
                "suspicious": suspicious
            })

        return results
