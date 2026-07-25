import os

import sib_api_v3_sdk
from fastapi import HTTPException
from sib_api_v3_sdk.rest import ApiException


def send_verification_code(email: str, code: str):
    configuration = sib_api_v3_sdk.Configuration()
    configuration.api_key["api-key"] = os.getenv("BREVO_API_KEY")
    api_instance = sib_api_v3_sdk.TransactionalEmailsApi(sib_api_v3_sdk.ApiClient(configuration))

    sender = {"name": "IITJ SSO", "email": "rathva.1@iitj.ac.in"}
    subject = "Verification code for IIT SSO"
    to = [{"email": email, "name": "New SSO User"}]
    html_content = f"<h1>Your verification code is: {code}</h1>"
    reply_to = {"email": os.getenv("EMAIL"), "name": "SSO IITJ"}

    send_smtp_email = sib_api_v3_sdk.SendSmtpEmail(
        to=to,
        reply_to=reply_to,
        html_content=html_content,
        sender=sender,
        subject=subject,
    )

    try:
        api_response = api_instance.send_transac_email(send_smtp_email)
        print(api_response)
        return {"message": "Email sent successfully"}

    except ApiException as e:
        print("Exception when calling SMTPApi->send_transac_email: %s\n" % e)
        raise HTTPException(status_code=500, detail="Failed to send Verification Code email.")
