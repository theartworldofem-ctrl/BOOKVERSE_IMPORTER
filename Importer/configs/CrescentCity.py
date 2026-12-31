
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
    "universe": "crescent_city",

    # WIKI SETTINGS
    "wiki_name": "Crescent City",
    "api_url": "https://crescentcity.fandom.com/api.php",
    "character_category": "Characters",
    "wiki_base_url":"https://crescentcity.fandom.com",
    # EXTRACTION SETTINGS
    "character_namespace": 0,
    "include_subcategories": False,

    # GOOGLE SHEETS
    "spreadsheet_id": "1_HoY0r1ipBtTazZeEJ_NI4R8h5C0JRWaW6AIEr6bUA4",
    "sheet_name": "CC Characters",

    # OUTPUT
    "output_folder": "output/Crescent City",
    "preview_file": "output/CrescentCity/crescent_city_preview.csv",
    "extracted_file": "output/CrescentCity/crescent_city_extracted.csv",
    "map_characters_file": "output/CrescentCity/crescent_city_mappedchar.csv",
    "map_to_sheets_file": "output/CrescentCity/crescent_city_map_to_sheets.csv",

    # IMPORT BEHAVIOR
    "dry_run": False,
    "overwrite_existing": True,

    
}