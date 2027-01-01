import csv
import os
import re

from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from pathlib import Path

# BASE_DIR = Path(__file__).resolve().parent

# CSV_FILE = BASE_DIR / "acotar_mapped_preview.csv"

# SPREADSHEET_ID = "1_HoY0r1ipBtTazZeEJ_NI4R8h5C0JRWaW6AIEr6bUA4"
# SHEET_NAME = "Characters"

# # Keep True until you have reviewed the preview!
# DRY_RUN = False

# SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
# # OVERWRITE_EXISTING = True

# # These columns are never imported or changed.
# SKIP_COLUMNS = {
#     "Image",
#     "Image Link",
#     "Artwork Source"
# }

# # New columns to add if they don't exist.
# NEW_COLUMNS = [
#     "Family",
#     "Aliases",
#     "Trivia",
#     "Wiki URL",
#     "Book Appearances",
#     "Status",
#     "Other Infobox Information"
# ]


# ---------------------------------
# GOOGLE AUTHENTICATION
# ---------------------------------

def get_service():
    SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
    BASE_DIR = Path(__file__).resolve().parent.parent

    print(BASE_DIR)
    CREDENTIALS_FILE = BASE_DIR / "Credentials" / "credentials.json"
    credentials = None


    if os.path.exists("token.json"):
        credentials = Credentials.from_authorized_user_file(
            "token.json", SCOPES
        )

    if not credentials or not credentials.valid:
        if credentials and credentials.expired and credentials.refresh_token:
            credentials.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(str(CREDENTIALS_FILE),scopes=SCOPES)
            credentials = flow.run_local_server(port=0)

        with open("token.json", "w") as token:
            token.write(credentials.to_json())

    return build("sheets", "v4", credentials=credentials)


# ---------------------------------
# HELPERS
# ---------------------------------

def normalize(value):
    return re.sub(r"\s+", " ", str(value or "")).strip().casefold()


def column_letter(number):
    result = ""
    while number:
        number, remainder = divmod(number - 1, 26)
        result = chr(65 + remainder) + result
    return result



def map_to_sheets(csv_file, SPREADSHEET_ID, SHEET_NAME, DRY_RUN, OVERWRITE_EXISTING):
    # Get the main Importer directory
    BASE_DIR = Path(__file__).resolve().parent.parent

    # Build file paths
    csv_file = BASE_DIR / csv_file

    # SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]

    # These columns are never imported or changed.
    SKIP_COLUMNS = {
        # "Image",
        # "Image Link",
        # "Artwork Source"
    }

    # New columns to add if they don't exist.
    NEW_COLUMNS = [
        "Family",
        "Aliases",
        "Trivia",
        "Wiki URL",
        "Book Appearances",
        "Status",
        "Other Infobox Information",
        "Image",
        "Image Link",
        "Artwork Source"
    ]
     
    
    # ---------------------------------
    # LOAD CSV
    # ---------------------------------

    with open(csv_file, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        wiki_characters = list(reader)

    print(f"Loaded {len(wiki_characters)} wiki characters.")


    print("\nFIRST 30 WIKI ENTRIES:")

    for character in wiki_characters[:30]:
        print(character.get("Character Name"))

    print("\nCSV HEADERS:")

    for header in wiki_characters[0].keys():
        print("-", header)
    # ---------------------------------
    # CONNECT TO GOOGLE SHEETS
    # ---------------------------------

    service = get_service()

    result = service.spreadsheets().values().get(
        spreadsheetId=SPREADSHEET_ID,
        range=f"{SHEET_NAME}!A1:ZZ"
    ).execute()

    sheet_data = result.get("values", [])

    if not sheet_data:
        raise ValueError("The Google Sheet appears to be empty.")

    headers = sheet_data[0]
    existing_rows = sheet_data[1:]



    print("\nCOLUMN POSITION CHECK:")

    for index, header in enumerate(headers):
        if normalize(header) in {
            normalize("Character Name"),
            normalize("Species"),
            normalize("Powers")
        }:
            print(f"Index {index}: {header}")

    # Keep the actual existing header text, including trailing spaces.
    header_lookup = {
        normalize(header): index
        for index, header in enumerate(headers)
    }

    # Add any missing columns to our planned header list.
    new_headers = list(headers)

    for column in NEW_COLUMNS:
        if normalize(column) not in header_lookup:
            header_lookup[normalize(column)] = len(new_headers)
            new_headers.append(column)

    # Map existing characters by name.
    character_lookup = {}

    for row_number, row in enumerate(existing_rows, start=2):
        name_index = header_lookup.get(normalize("Character Name"))

        if name_index is not None and name_index < len(row):
            name = normalize(row[name_index])

            if name:
                character_lookup[name] = (row_number, row)


    print("\nPELIA SHEET ROW CHECK:")

    for name in ["pelias", "theia", "thesan"]:
        if name in character_lookup:
            row_number, row = character_lookup[name]

            print(f"\n{name.title()} (row {row_number}):")

            for column in ["Character Name", "Species", "Powers"]:
                index = header_lookup[normalize(column)]

                value = row[index] if index < len(row) else ""

                print(f"{column}: {value}")




    # ---------------------------------
    # PREPARE MAPPING
    # ---------------------------------

    updates = []
    new_rows = []

    matched = 0
    appended = 0
    filled_cells = 0
    overwritten_cells = 0

    for character in wiki_characters:

        name = normalize(character.get("Character Name"))

        if not name:
            continue

        if name in character_lookup:
            row_number, existing_row = character_lookup[name]
            matched += 1

            for csv_header, value in character.items():

                target_index = header_lookup.get(normalize(csv_header))

                if target_index is None:
                    continue

                if normalize(csv_header) in {
                    normalize(column) for column in SKIP_COLUMNS
                }:
                    continue

                value = (value or "").strip()

                if not value:
                    continue

                current_value = (
                    existing_row[target_index]
                    if target_index < len(existing_row)
                    else ""
                )






                # check if google sheets match wiki imported csv fields
                if normalize(csv_header) == normalize("Powers"):
                                print(
                                    f"{name}: "
                                    f"Existing = {current_value} | "
                                    f"Wiki = {value}"
                                )








                # Decide whether to update this cell.
                should_update = (
                    not str(current_value).strip()
                    or OVERWRITE_EXISTING
                )

                if should_update:
                    cell = (
                        f"{SHEET_NAME}!"
                        f"{column_letter(target_index + 1)}{row_number}"
                    )

                    updates.append({
                        "range": cell,
                        "values": [[value]]
                    })

                    if str(current_value).strip():
                        overwritten_cells += 1
                    else:
                        filled_cells += 1
        else:
            # Character does not exist: prepare a new row.
            new_row = [""] * len(new_headers)

            for csv_header, value in character.items():

                target_index = header_lookup.get(normalize(csv_header))

                if target_index is None:
                    continue

                if normalize(csv_header) in {
                    normalize(column) for column in SKIP_COLUMNS
                }:
                    continue

                new_row[target_index] = (value or "").strip()

            new_rows.append(new_row)
            appended += 1


    # ---------------------------------
    # PREVIEW
    # ---------------------------------

    print("\n========== IMPORT PREVIEW ==========")
    print(f"Wiki characters: {len(wiki_characters)}")
    print(f"Matched existing characters: {matched}")
    print(f"New characters to append: {appended}")
    print(f"Blank cells to fill: {filled_cells}")
    if OVERWRITE_EXISTING:
        print("Existing nonblank cells WILL be overwritten when wiki data is available.")
    else:
        print("Existing nonblank cells will be preserved.")
    print("\nNew columns to add:")

    for column in new_headers[len(headers):]:
        print(f"- {column}")

    # print("\nImage columns will not be changed.")
    # print("Existing nonblank cells will be preserved.")

    if DRY_RUN:
        print("\nPREVIEW ONLY: No spreadsheet changes made.")

    else:
        # Add missing headers.
        if len(new_headers) > len(headers):
            end_column = column_letter(len(new_headers))

            service.spreadsheets().values().update(
                spreadsheetId=SPREADSHEET_ID,
                range=f"{SHEET_NAME}!A1:{end_column}1",
                valueInputOption="RAW",
                body={"values": [new_headers]}
            ).execute()

        # Fill blank cells in existing characters.
        if updates:
            service.spreadsheets().values().batchUpdate(
                spreadsheetId=SPREADSHEET_ID,
                body={
                    "valueInputOption": "RAW",
                    "data": updates
                }
            ).execute()

        # Append new characters.
        if new_rows:
            service.spreadsheets().values().append(
                spreadsheetId=SPREADSHEET_ID,
                range=f"{SHEET_NAME}!A1",
                valueInputOption="RAW",
                insertDataOption="INSERT_ROWS",
                body={"values": new_rows}
            ).execute()

        print("\nIMPORT COMPLETE!")
