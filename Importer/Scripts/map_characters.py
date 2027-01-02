import csv
import re
from pathlib import Path

def parse_infobox(raw_text):
    fields = {}

    for item in raw_text.split(";"):
        if ":" not in item:
            continue

        label, value = item.split(":", 1)

        label = label.strip()
        # Remove extra leading colons and whitespace
        value = re.sub(r"^\s*:+\s*", "", value).strip()

        if label and value:
            fields[label.lower()] = value

    return fields


def extract_mates(romances):
    matches = re.findall(
        r"([^;]+?)\s*\(\s*mate\s*\)",
        romances,
        flags=re.IGNORECASE
    )

    return "; ".join(name.strip() for name in matches)
def normalize_multi_values(value):
    if not value:
        return ""

    # Split on existing pipes or semicolons
    values = re.split(r"[|;]", value)

    # Remove extra whitespace and empty entries
    values = [
        item.strip()
        for item in values
        if item.strip()
    ]

    # Remove duplicates while preserving original order
    unique_values = list(dict.fromkeys(values))

    return " | ".join(unique_values)

def map_character(character):
    fields = parse_infobox(character.get("Infobox Fields", ""))

    romances = fields.get("romances", "")

    mapped = {
        "Character Name": character.get("Character Name", ""),
        "Aliases": fields.get("also known as", ""),
        "Titles": fields.get("title(s)", ""),
        "Species": fields.get("species", ""),
        "Blood": fields.get("blood", ""),
        "Powers": normalize_multi_values(fields.get("powers", "")),
        "Eye Color": fields.get("eye color", ""),
        "Hair Color": fields.get("hair color", ""),
        "Skin Color": fields.get("skin color", ""),
        "Mate": extract_mates(romances),
        "Relations": romances,
        "Family": fields.get("family", ""),
        "Book Appearances": normalize_multi_values(fields.get("appearances", "")),
        "Status": fields.get("status", ""),
        "General Notes/Description": "",
        "Trivia": "",
        "Wiki URL": character.get("Wiki URL", ""),
        "Image": character.get("Image", ""),
        "Image Link": character.get("Image Link", ""),
        "Artwork Source": character.get("Artwork Source", ""),
        "Artwork Source Link": character.get("Artwork Source Link", "")

    }

    known_fields = {
        "full name",
        "also known as",
        "title(s)",
        "date of birth",
        "age",
        "species",
        "blood",
        "powers",
        "home",
        "status",
        "gender",
        "eye color",
        "hair color",
        "skin color",
        "family",
        "romances",
        "appearances",
        "graphic audio performed by"
    }

    unmapped = {
        key: value
        for key, value in fields.items()
        if key not in known_fields
    }

    mapped["Other Infobox Information"] = "; ".join(
        f"{key}: {value}"
        for key, value in unmapped.items()
    )

    return mapped


def map_characters(input_file, output_file):

    # Get the main Importer directory
    BASE_DIR = Path(__file__).resolve().parent.parent

    # Build file paths
    input_file = BASE_DIR / input_file
    output_file = BASE_DIR / output_file

    if not input_file.exists():
        raise FileNotFoundError(input_file)

    with open(input_file, encoding="utf-8-sig") as file:
        characters = list(csv.DictReader(file))

    mapped_characters = [
        map_character(character)
        for character in characters
    ]

    if not mapped_characters:
        print("No characters found.")
        return

    headers = list(mapped_characters[0].keys())

    with open(
        output_file,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        writer.writerows(mapped_characters)

    print(f"Mapped {len(mapped_characters)} characters.")
    print(f"Preview saved to: {output_file}")
