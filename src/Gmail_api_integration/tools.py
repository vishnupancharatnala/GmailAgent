from src.Gmail_api_integration.gmail_services import GmailService


class GmailTools:
    def __init__(self, service):
        self.gmail = GmailService(service)

    def send_email(self, args):
        return self.gmail.send_email(
            args["to"],
            args["subject"],
            args["body"]
        )

    def list_emails(self, args):
        return self.gmail.list_emails(
            args.get("max_results", 10)
        )

    def search_emails(self, args):
        return self.gmail.search_emails(
            args["query"],
            args.get("max_results", 5)
        )

    def read_email(self, args):
        return self.gmail.read_email(
            args["message_id"]
        )