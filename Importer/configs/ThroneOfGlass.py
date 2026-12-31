
# Setting	Purpose
# api_url	Which wiki API to retrieve information from
# character_category	Which wiki category contains the characters
# character_namespace	Which page namespace to retrieve
# spreadsheet_id	Which Google spreadsheet receives the data
# sheet_name	Which tab within that spreadsheet to update
# output_folder	Where the extracted files are saved
# dry_run	Whether to preview changes without writing
# overwrite_existing	Whether existing spreadsheet information can be replaced


CONFIG = {
    # GENERAL
    "universe": "throne_of_glass",
    "import_images": True,
    # WIKI SETTINGS
    "wiki_name": "Throne of Glass",
    "api_url": "https://throneofglass.fandom.com/api.php",
    "character_category": "Characters",
    "wiki_base_url":"https://throneofglass.fandom.com/api.php",
    # EXTRACTION SETTINGS
    "character_namespace": 0,
    "include_subcategories": False,

    # GOOGLE SHEETS
    "spreadsheet_id": "1_HoY0r1ipBtTazZeEJ_NI4R8h5C0JRWaW6AIEr6bUA4",
    "sheet_name": "TOG Characters",

    # OUTPUT
    "output_folder": "output/Throne of Glass",
    "preview_file": "output/Throne of Glass/tog_preview.csv",
    "extracted_file": "output/Throne of Glass/tog_extracted.csv",
    "map_characters_file": "output/Throne of Glass/tog_mappedchar.csv",

    # IMPORT BEHAVIOR
    "dry_run": True,
    "overwrite_existing": True,

    
}