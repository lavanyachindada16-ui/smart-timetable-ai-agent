from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/calendar"]

def get_calendar_service():
    flow = InstalledAppFlow.from_client_secrets_file(
        "credentials.json",
        SCOPES
    )

    creds = flow.run_local_server(
        host="0.0.0.0",
        port=8080,
        open_browser=False
    )

    service = build(
        "calendar",
        "v3",
        credentials=creds
    )

    return service