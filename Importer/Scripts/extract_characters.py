
import csv
import re
import requests
from pathlib import Path
from bs4 import BeautifulSoup, Tag
from urllib.parse import urljoin, urlparse, unquote
# BASE_DIR = Path(__file__).parent
# # API_URL = "https://acourtofthornsandroses.fandom.com/api.php"

# # INPUT_FILE = BASE_DIR / "acotar_preview.csv"
# # OUTPUT_FILE = BASE_DIR / "acotar_character_details.csv"

HEADERS = {
    "User-Agent": "TheArtWorldOfEmCharacterImporter/1.0"
}


def get_article(api_url, title):
    response = requests.get(
        api_url,
        params={
            "action": "parse",
            "page": title,
            "prop": "text",
            "format": "json"
        },
        headers=HEADERS,
        timeout=30
    )

    response.raise_for_status()
    data = response.json()

    if "error" in data:
        print(f"Could not retrieve {title}: {data['error']['info']}")
        return None

    return data.get("parse", {}).get("text", {}).get("*", "")


def clean_text(value):
    soup = BeautifulSoup(value, "html.parser")

    for element in soup.select(
        "script, style, .pi-image, figure, .gallery, .wikia-gallery"
    ):
        element.decompose()

    return " ".join(soup.stripped_strings)

def clean_infobox_value(value):
    if not value:
        return ""

    # Remove one or more leading colons and surrounding whitespace
    return re.sub(r"^\s*:+\s*", "", value).strip()

def extract_infobox(html, api_url, import_images):
    soup = BeautifulSoup(html, "html.parser")
    details = {}
    image_filename = ""
    image_url = ""
    artwork_source = ""
    artwork_source_link = ""

    infobox = soup.select_one(".portable-infobox")

    
    if not infobox:
        return details, image_filename, image_url, artwork_source, artwork_source_link   # Extract the infobox image if enabled
    if import_images:

        # Extract the infobox image
        image = infobox.select_one(".pi-image-thumbnail, .pi-image img")
        # Extract the artwork credit/caption
        caption = infobox.select_one(
            ".pi-image-caption, .pi-caption, figcaption"
        )

        # if caption:
        #     artwork_source = caption.get_text(" ", strip=True)
        # Extract artwork credit/caption
        caption = infobox.select_one(
            ".pi-image-caption, .pi-caption, figcaption"
        )

        if caption:
            artwork_source = caption.get_text(" ", strip=True)

            # Extract the first link in the caption
            source_link = caption.select_one("a[href]")

            if source_link:
                artwork_source_link = urljoin(
                    api_url,
                    source_link.get("href")
                )
            if image:
                image_url = (
                    image.get("src")
                    or image.get("data-src")
                    or image.get("data-original")
                )

                if image_url:
                    image_url = urljoin(
                        api_url,
                        image_url
                    )

                    image_filename = unquote(
                        urlparse(image_url).path.split("/")[-1]
                    )

    for item in infobox.select(".pi-item.pi-data"):
        label = item.select_one(".pi-data-label")
        value = item.select_one(".pi-data-value")

        if not label or not value:
            continue

        field = label.get_text(" ", strip=True)
        field_lower = field.lower()
    
    
        # Separate actual HTML list items
        # Case 1: Values are arranged in HTML list items

        list_items = value.select("li")

        if list_items:
            values = [
                li.get_text(" ", strip=True)
                for li in list_items
                if li.get_text(" ", strip=True)
            ]
        else:
            # Case 2: Values are separated by HTML line breaks
            br_elements = value.find_all("br")

            if br_elements:
                values = []
                current = []

                for child in value.children:
                    if isinstance(child, Tag) and child.name == "br":
                        text = BeautifulSoup(
                            "".join(str(part) for part in current),
                            "html.parser"
                        ).get_text(" ", strip=True)

                        if text:
                            values.append(text)

                        current = []
                    else:
                        current.append(child)

                text = BeautifulSoup(
                    "".join(str(part) for part in current),
                    "html.parser"
                ).get_text(" ", strip=True)

                if text:
                    values.append(text)

            else:
                # Case 3: Values are in separate block elements
                blocks = value.find_all(
                    ["div", "p"],
                    recursive=False
                )

                if len(blocks) > 1:
                    values = [
                        block.get_text(" ", strip=True)
                        for block in blocks
                        if block.get_text(" ", strip=True)
                    ]
                else:
                    text = value.get_text(" ", strip=True)
                    values = [text] if text else []
        # Clean up extra leading colons from infobox values
        # values = [
        #     value.strip().lstrip(":").strip()
        #     for value in values
        # ]
        values = [
            clean_infobox_value(value)
            for value in values
        ]
        field_value = " | ".join(values)

        if field_value:
            details[field] = field_value

    return details, image_filename, image_url, artwork_source, artwork_source_link

def extract_characters(input_file, output_file, api_url, import_images):

    # Get the main Importer directory
    BASE_DIR = Path(__file__).resolve().parent.parent

    # Build file paths
    input_file = BASE_DIR / input_file
    output_file = BASE_DIR / output_file
    
    if not input_file.exists():
        raise FileNotFoundError(
            f"Missing preview file: {input_file}"
        )

    with open(input_file, encoding="utf-8-sig") as file:
        characters = list(csv.DictReader(file))

    output = []

    for index, character in enumerate(characters, start=1):
        name = character["Character Name"]

        print(f"[{index}/{len(characters)}] Reading {name}")

        html = get_article(api_url,name)

        if not html:
            continue

        details, image, image_link, artwork_source, artwork_source_link = extract_infobox(
            html,
            api_url,
            import_images
        )
        output.append({
            "Character Name": name,
            "Wiki URL": character["Wiki URL"],
            "Image": image,
            "Image Link": image_link,
            "Artwork Source": artwork_source,
            "Artwork Source Link": artwork_source_link,
            "Infobox Fields": "; ".join(
                f"{key}: {value}"
                for key, value in details.items()
            ),
            "Article Text": clean_text(html)
        })

    if output:
        headers = [
            "Character Name",
            "Wiki URL",
            "Image",
            "Image Link",
            "Artwork Source",
            "Artwork Source Link",
            "Infobox Fields",
            "Article Text"
        ]

        with open(
            output_file,
            "w",
            newline="",
            encoding="utf-8-sig"
        ) as file:
            writer = csv.DictWriter(file, fieldnames=headers)
            writer.writeheader()
            writer.writerows(output)

    print(f"\nFinished! Extracted {len(output)} articles.")
    print(f"Saved to: {output_file}")


