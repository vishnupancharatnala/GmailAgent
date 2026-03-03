import base64
from email.message import EmailMessage


class GmailService:
    def __init__(self, service):
        self.service = service

    def send_email(self, to, subject, body):
        message = EmailMessage()
        message.set_content(body)
        message["To"] = to
        message["Subject"] = subject

        encoded_message = base64.urlsafe_b64encode(
            message.as_bytes()
        ).decode()

        self.service.users().messages().send(
            userId="me",
            body={"raw": encoded_message}
        ).execute()

        return "Email sent successfully"

    def list_emails(self, max_results=10):
        results = self.service.users().messages().list(
            userId="me",
            maxResults=max_results
        ).execute()

        messages = results.get("messages", [])
        email_list = []

        for msg in messages:
            msg_data = self.service.users().messages().get(
                userId="me",
                id=msg["id"]
            ).execute()

            headers = msg_data["payload"]["headers"]
            subject = next(
                (h["value"] for h in headers if h["name"] == "Subject"),
                "No Subject"
            )

            email_list.append({
                "id": msg["id"],
                "subject": subject
            })

        return email_list

    def search_emails(self, query, max_results=5):
        results = self.service.users().messages().list(
            userId="me",
            q=query,
            maxResults=max_results
        ).execute()

        return results.get("messages", [])

    def read_email(self, message_id):
        msg = self.service.users().messages().get(
            userId="me",
            id=message_id,
            format="full"
        ).execute()

        return msg