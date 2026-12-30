# 🛡️ MailShield AI

**Intelligent Spam, Fake & Phishing Email Classifier**

MailShield AI is a Python-based email security assistant built with Streamlit. It analyzes suspicious emails by inspecting the sender, subject, body, and embedded URLs to calculate a risk score, classify potential threats, and recommend actionable safety steps.

---

## ✨ Features

* **Multi-Category Threat Detection:** Scans email content for phishing phrases, spam/promotional language, urgency manipulation, and requests for sensitive credentials (passwords, OTPs, CVVs, etc.).
* **Suspicious URL Inspection:** Automatically extracts external links and flags high-risk indicators such as:
  * Punycode domains (`xn--`)
  * Raw IP address URLs
  * Unusually long domains (> 35 characters)
  * Excessive hyphens (3 or more)
* **Weighted Risk Scoring (0–100):** Calculates a transparent risk score based on detected indicators and explains *why* an email was flagged.
* **Actionable Safety Guidance:** Provides tailored next steps depending on whether an email is classified as **Likely Safe**, **Spam / Suspicious**, or **Phishing**.
* **Technical Details View:** Includes an expandable JSON view showing raw detection findings for transparency and debugging.

---

## 📊 Risk Scoring Thresholds

| Risk Score | Classification | Recommended Response |
| :--- | :--- | :--- |
| **0 – 24** | 🟢 **Likely Safe** | No major warning signs detected; verify unexpected requests independently. |
| **25 – 54** | 🟡 **Spam / Suspicious** | Avoid suspicious links, verify the sender address, and mark as spam if unsolicited. |
| **55 – 100** | 🔴 **Phishing** | Do not click any links or share credentials/OTPs; report the email immediately. |

---

## 📂 Project Structure

```text
MailShield-AI/
├── app.py              # Streamlit web interface and dashboard
├── agent.py            # EmailSecurityAgent orchestrating detection and actions
├── detector.py         # ThreatDetector for keyword and URL pattern matching
├── risk_engine.py      # RiskEngine for weighted scoring and classification
└── requirements.txt    # Project dependencies
```

---

## 🛠️ Technologies Used

* **Language:** Python 3.x
* **Web Framework:** Streamlit
* **Pattern Matching & Parsing:** Built-in `re` (Regular Expressions) and `urllib.parse`

---

## 🚀 Getting Started

### Prerequisites

Make sure you have Python installed on your system.

### Installation

1. **Clone the repository** (or download the project files):
   ```bash
   git clone <your-repository-url>
   cd MailShield-AI
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

Launch the Streamlit web app with:
```bash
streamlit run app.py
```

The application will open automatically in your default web browser (typically at `http://localhost:8501`).

---

## 🔮 Future Scope

* Integration of machine learning / NLP models for context-aware phishing detection
* Attachment scanning and metadata analysis
* Direct email client / inbox integration (IMAP/API)
* Automated sender reputation and domain age checks

---

## 👨‍💻 Author

**Karthikeyan S**  
Department of Artificial Intelligence and Data Science  
Meenakshi College of Engineering (3rd Year, Section A)  
Reg. No.: `311424243303`
