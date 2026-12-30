from detector import ThreatDetector
from risk_engine import RiskEngine


class EmailSecurityAgent:

    def __init__(self):

        self.detector = ThreatDetector()
        self.risk_engine = RiskEngine()

    def analyze(self, sender, subject, body):

        email = f"""
        Sender: {sender}
        Subject: {subject}
        Message: {body}
        """

        detection = self.detector.detect(email)

        risk = self.risk_engine.calculate(detection)

        classification = risk["classification"]

        if classification == "Phishing":

            actions = [
                "Do not click any links.",
                "Do not share passwords or OTPs.",
                "Report the email as phishing.",
                "Verify the sender independently."
            ]

        elif classification == "Spam / Suspicious":

            actions = [
                "Avoid suspicious links.",
                "Verify the sender address.",
                "Do not download unexpected attachments.",
                "Mark as spam if unsolicited."
            ]

        else:

            actions = [
                "No major warning signs detected.",
                "Verify unexpected requests independently.",
                "Inspect links before opening."
            ]

        return {
            "classification": classification,
            "risk_score": risk["score"],
            "reasons": risk["reasons"],
            "actions": actions,
            "detection": detection
        }
