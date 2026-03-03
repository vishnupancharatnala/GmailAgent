from typing import List, Dict, Any
from mcp.server.fastmcp import FastMCP
from src.Gmail_api_integration.gmail_services import GmailService
from src.Gmail_api_integration.auth import get_gmail_service


mcp = FastMCP("gmail-mcp-server")

# Initialize Gmail service once
service = get_gmail_service()
gmail_service = GmailService(service)


@mcp.tool()
def send_email(to: str,subject: str,body: str) -> Dict[str, str]:
    """
    Send an email using Gmail.

    Args:
        to (str): Recipient email address.
        subject (str): Subject of the email.
        body (str): Body content of the email.

    Returns:
        Dict[str, str]: A status message indicating success.
    """
    return gmail_service.send_email(
        to=to,
        subject=subject,
        body=body
    )


@mcp.tool()
def list_emails(max_results: int = 10) -> List[Dict[str, Any]]:
    """
    Retrieve a list of recent emails.

    Args:
        max_results (int, optional): Maximum number of emails to fetch.
            Defaults to 10.

    Returns:
        List[Dict[str, Any]]: A list of email metadata objects.
    """
    return gmail_service.list_emails(
        max_results=max_results
    )


@mcp.tool()
def search_emails(query: str,max_results: int = 5) -> List[Dict[str, Any]]:
    """
    Search emails in Gmail using Gmail query syntax.

    Args:
        query (str): Gmail search query (e.g., 'from:someone@gmail.com').
        max_results (int, optional): Maximum number of results to return.
            Defaults to 5.

    Returns:
        List[Dict[str, Any]]: List of matching email metadata.
    """
    return gmail_service.search_emails(
        query=query,
        max_results=max_results
    )


@mcp.tool()
def read_email(message_id: str) -> Dict[str, Any]:
    """
    Retrieve full details of a specific email.

    Args:
        message_id (str): The Gmail message ID.

    Returns:
        Dict[str, Any]: Full email data including headers and body.
    """
    return gmail_service.read_email(
        message_id=message_id
    )


if __name__ == "__main__":
    mcp.run()