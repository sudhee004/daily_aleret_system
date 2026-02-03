import base64
from email.mime.text import MIMEText
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/gmail.send"]

def send_email(job_list):
    flow = InstalledAppFlow.from_client_secrets_file(
        "credentials.json", SCOPES
    )
    creds = flow.run_local_server(port=0)

    service = build("gmail", "v1", credentials=creds)

    body = "<h2>📊 Entry-Level Data Analyst Jobs (Last 12 Hours)</h2><ul>"
    for job in job_list:
        body += f"""
        <li>
            <b>{job['title']}</b><br>
            {job['company']} – {job['location']}<br>
            <a href="{job['link']}">Apply Here</a>
        </li><br>
        """
    body += "</ul>"

    message = MIMEText(body, "html")
    message["to"] = "sudhee2004s@gmail.com"
    message["subject"] = "Daily Data Analyst Jobs – Fresh Openings"

    raw = base64.urlsafe_b64encode(message.as_bytes()).decode()
    service.users().messages().send(
        userId="me", body={"raw": raw}
    ).execute()
