# connects to the fandom wiki api of your choice and downloads character data
# outputs a .csv file
# just obtains book appearances... i think? and character names? 
# 


import csv
import requests
from pathlib import Path
from urllib.parse import quote

API_URL = "https://acourtofthornsandroses.fandom.com/api.php"

OUTPUT_FILE = Path(__file__).parent / "acotar_preview.csv"

HEADERS = {
    "User-Agent": "TheArtWorldOfEmCharacterImporter/1.0"
}


def get_acotar_characters():
    characters = []
    continuation = {}

    print("Connecting to the FANDOM wiki...")

    while True:
        params = {
            "action": "query",
            "generator": "categorymembers",
            "gcmtitle": "Category:Characters",
            "gcmtype": "page",
            "gcmlimit": "max",
            "prop": "extracts|categories",
            "cllimit": "max",
            "exintro": "1",
            "explaintext": "1",
            "format": "json",
            **continuation
        }

        response = requests.get(
            API_URL,
            params=params,
            headers=HEADERS,
            timeout=30
        )

        response.raise_for_status()
        data = response.json()

        if "error" in data:
            raise RuntimeError(data["error"]["info"])

        pages = data.get("query", {}).get("pages", {})

        for page in pages.values():
            title = page.get("title", "")

            categories = [
                category["title"].replace("Category:", "")
                for category in page.get("categories", [])
            ]

            wiki_url = (
                "https://acourtofthornsandroses.fandom.com/wiki/"
                + quote(title.replace(" ", "_"), safe="()'")
            )

            characters.append({
                "Character Name": title,
                "Wiki Page ID": page.get("pageid", ""),
                "Wiki URL": wiki_url,
                "Categories": ", ".join(categories),
                "Article Introduction": page.get("extract", "")
            })

        continuation = data.get("continue", {})

        if not continuation:
            break

    return characters


def save_preview(characters):
    if not characters:
        print("No pages were found.")
        return

    headers = [
        "Character Name",
        "Wiki Page ID",
        "Wiki URL",
        "Categories",
        "Article Introduction"
    ]

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        writer.writerows(characters)

    print(f"\nFound {len(characters)} wiki pages.")
    print(f"Preview saved to: {OUTPUT_FILE}")


def main():
    try:
        characters = get_acotar_characters()
        save_preview(characters)

    except requests.RequestException as error:
        print(f"Connection error: {error}")

    except Exception as error:
        print(f"Something went wrong: {error}")


if __name__ == "__main__":
    main()
