import streamlit as st

from agent import EmailSecurityAgent


st.set_page_config(
    page_title="MailShield AI",
    page_icon="🛡️",
    layout="wide"
)

agent = EmailSecurityAgent()

st.title("🛡️ MailShield AI")

st.subheader(
    "Intelligent Spam, Fake & Phishing Email Classifier"
)

st.write(
    "Analyze suspicious emails and identify potential "
    "security threats using an AI-assisted detection agent."
)

st.divider()

sender = st.text_input(
    "Sender Email Address",
    placeholder="example@gmail.com"
)

subject = st.text_input(
    "Email Subject",
    placeholder="Enter email subject"
)

body = st.text_area(
    "Email Content",
    height=250,
    placeholder="Paste your email content here..."
)

if st.button("Analyze Email", type="primary"):

    if not subject.strip() and not body.strip():

        st.warning("Please enter an email to analyze.")

    else:

        result = agent.analyze(
            sender,
            subject,
            body
        )

        st.divider()

        st.subheader("Analysis Results")

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Risk Score",
                f"{result['risk_score']} / 100"
            )

        with col2:

            st.metric(
                "Classification",
                result["classification"]
            )

        classification = result["classification"]

        if classification == "Phishing":

            st.error("High-risk phishing indicators detected!")

        elif classification == "Spam / Suspicious":

            st.warning("Suspicious email detected!")

        else:

            st.success("No major threats detected.")

        st.subheader("Detection Reasons")

        if result["reasons"]:

            for reason in result["reasons"]:
                st.write("🔍", reason)

        else:

            st.write("No notable suspicious indicators found.")

        st.subheader("Recommended Actions")

        for action in result["actions"]:
            st.write("✅", action)

        with st.expander("Technical Detection Details"):

            st.json(result["detection"])
