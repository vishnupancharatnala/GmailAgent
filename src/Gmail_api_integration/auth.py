import os
import pickle
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from config.config import SCOPES, CREDENTIALS_FILE, TOKEN_FILE


def get_gmail_service():
    """
    Authenticate and return Gmail service client.

    Handles:
    - Token loading
    - Token refresh
    - First-time OAuth login
    """

    creds = None

    # Load existing token
    if os.path.exists(TOKEN_FILE):
        with open(TOKEN_FILE, "rb") as token:
            creds = pickle.load(token)
            print("Have token, checking validity...")

    # If token exists but expired → refresh
    if creds and creds.expired and creds.refresh_token:
        print("Refreshing expired token...")
        creds.refresh(Request())

        with open(TOKEN_FILE, "wb") as token:
            pickle.dump(creds, token)

    # If no token OR refresh failed → full OAuth
    if not creds or not creds.valid:
        print("Running full OAuth flow...")
        flow = InstalledAppFlow.from_client_secrets_file(
            CREDENTIALS_FILE,
            SCOPES
        )
        creds = flow.run_local_server(port=0)

        with open(TOKEN_FILE, "wb") as token:
            pickle.dump(creds, token)

    service = build("gmail", "v1", credentials=creds)
    return service