class RiskEngine:

    def calculate(self, detection):

        score = 0
        reasons = []

        phishing = detection["phishing"]
        spam = detection["spam"]
        urgency = detection["urgency"]
        credentials = detection["credentials"]
        urls = detection["urls"]

        if phishing:
            score += min(25, 10 + len(phishing) * 5)
            reasons.append("Phishing-related language detected")

        if spam:
            score += min(20, len(spam) * 5)
            reasons.append("Promotional or spam language detected")

        if urgency:
            score += min(15, len(urgency) * 5)
            reasons.append("Urgency manipulation detected")

        if credentials:
            score += min(25, 10 + len(credentials) * 5)
            reasons.append("Sensitive information references detected")

        if urls:
            score += min(10, len(urls) * 5)
            reasons.append("Email contains external links")

        for url in urls:

            if url["suspicious"]:
                score += 10
                reasons.append(
                    f"Suspicious URL: {url['domain']}"
                )

        score = min(score, 100)

        if score >= 55:
            classification = "Phishing"

        elif score >= 25:
            classification = "Spam / Suspicious"

        else:
            classification = "Likely Safe"

        return {
            "score": score,
            "classification": classification,
            "reasons": reasons
        }
