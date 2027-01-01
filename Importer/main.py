
# IMPORTS
from Scripts.importer import get_characters, save_preview
from Scripts.inspect_infobox import inspect_infobox
from Scripts.extract_characters import extract_characters
from Scripts.map_characters import map_characters
from Scripts.map_to_sheets import map_to_sheets

# CONFIGURATION
from configs.ThroneOfGlass import CONFIG


def main():

    print("\n================================")
    print("BOOKVERSE CHARACTER IMPORTER")
    print(f"Universe: {CONFIG['universe']}")
    print("================================\n")

    # STEP 1: Fetch character pages from the Wiki API
    print("STEP 1: Fetching characters...")

    characters = get_characters(
        api_url=CONFIG["api_url"],
        wiki_base_url=CONFIG["wiki_base_url"],
        category=CONFIG["character_category"]
    )

    # STEP 2: Save initial CSV preview
    print("\nSTEP 2: Saving character preview...")

    save_preview(
        characters,
        CONFIG["preview_file"]
    )

    # STEP 3: Inspect infoboxes
    # inspect_infobox.py
    print("\nSTEP 3: Inspecting character infobox...")

    inspect_infobox(output_file=CONFIG["preview_file"],
                api_url=CONFIG["api_url"])
    # STEP 4: Extract character data
    # extract_characters.py
    print("\nSTEP 3: Extracting character details...")
    extract_characters(input_file=CONFIG["preview_file"],output_file=CONFIG["extracted_file"], api_url=CONFIG["api_url"], import_images=CONFIG["import_images"])

    # STEP 5: Generate mapped CSV preview
    # map_characters.py
    map_characters(input_file=CONFIG["extracted_file"],output_file=CONFIG["map_characters_file"])
    # STEP 6: Map data to Google Sheets
    # map_to_sheets.py
    print("Mapping Character Data to Google Sheets")

    map_to_sheets(CONFIG["map_characters_file"], CONFIG["spreadsheet_id"], CONFIG["sheet_name"], CONFIG["dry_run"], CONFIG["overwrite_existing"])

    print("\nImporter process complete!")


if __name__ == "__main__":
    main()
