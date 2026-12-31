import csv
import json
import requests
from bs4 import BeautifulSoup
from pathlib import Path


# API_URL = "https://acourtofthornsandroses.fandom.com/api.php"

# Get the first character from your existing preview
from pathlib import Path

def inspect_infobox(output_file, api_url):

    BASE_DIR = Path(__file__).resolve().parent.parent
    CSV_FILE = BASE_DIR / output_file

    # Get the first character from the CSV preview
    with open(CSV_FILE, encoding="utf-8-sig") as file:
        characters = csv.DictReader(file)
        first_character = next(characters, None)

    if not first_character:
        print("No characters found in the preview file.")
        return

    character_name = first_character["Character Name"]

    print(f"Inspecting: {character_name}")

    response = requests.get(
        api_url,
        params={
            "action": "query",
            "prop": "pageprops",
            "titles": character_name,
            "format": "json"
        },
        headers={
            "User-Agent": "TheArtWorldOfEmCharacterImporter/1.0"
        },
        timeout=30
    )

    response.raise_for_status()
    data = response.json()

    pages = data.get("query", {}).get("pages", {})

    for page in pages.values():
        pageprops = page.get("pageprops", {})
        infobox_data = pageprops.get("infoboxes")

        if not infobox_data:
            print("No structured Portable Infobox found.")
            print("We'll inspect the article text instead.")
            continue

        if isinstance(infobox_data, str):
            infobox_data = json.loads(infobox_data)

        for infobox in infobox_data:
            for item in infobox.get("data", []):
                if item.get("type") != "data":
                    continue

                label = item.get("data", {}).get("label", "")
                value = item.get("data", {}).get("value", "")

                # # Ignore all image-related information
                # if any(word in label.lower() for word in [
                #     "image", "photo", "portrait", "artwork", "caption"
                # ]):
                    # continue

                clean_value = BeautifulSoup(
                    str(value), "html.parser"
                ).get_text(" ", strip=True)

                if label and clean_value:
                    print(f"{label}: {clean_value}")


