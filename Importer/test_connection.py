
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]

SPREADSHEET_ID = "1_HoY0r1ipBtTazZeEJ_NI4R8h5C0JRWaW6AIEr6bUA4"

flow = InstalledAppFlow.from_client_secrets_file(
    "credentials.json",
    SCOPES
)

credentials = flow.run_local_server(port=0)

service = build("sheets", "v4", credentials=credentials)

result = service.spreadsheets().values().get(
    spreadsheetId=SPREADSHEET_ID,
    range="Characters!A1:AW1"
).execute()

headers = result.get("values", [[]])[0]

print("\nSuccessfully connected!")
print(f"Found {len(headers)} columns:")
for header in headers:
    print(f"- {header}")
