from src.mcp.client.client_manager import MCPClientManager
from src.mcp.client.gmail_agent_client import GmailAgentMCPClient


class GmailAgent:
    """
    Main Agent class that interacts with MCP Client Manager.
    The agent does NOT directly call Gmail services.
    It only invokes tools through MCP.
    """

    def __init__(self):
        self.client_manager = MCPClientManager()
        self.client_manager.register_client(GmailAgentMCPClient())

    def run(self):
        print("Gmail Agent Ready")
        print("1. List Emails")
        print("2. Send Email")

        choice = input("Choose: ")

        if choice == "1":
            emails = self.client_manager.call_tool(
                "list_emails",
                {"max_results": 10}
            )

            print("\n--- Inbox ---")
            for e in emails:
                print(e)

        elif choice == "2":
            to = input("To: ")
            subject = input("Subject: ")
            body = input("Body: ")

            result = self.client_manager.call_tool(
                "send_email",
                {
                    "to": to,
                    "subject": subject,
                    "body": body
                }
            )

            print("\nResult:", result)

        else:
            print("Invalid choice")


if __name__ == "__main__":
    agent = GmailAgent()
    agent.run()