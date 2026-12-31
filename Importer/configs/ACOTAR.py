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
    "universe": "acotar",
    "import_images": True,

    # WIKI SETTINGS
    "wiki_name": "acotar",
    "api_url": "https://acourtofthornsandroses.fandom.com/api.php",
    "character_category": "Characters",
    "wiki_base_url":"https://acourtofthornsandroses.fandom.com",

    # EXTRACTION SETTINGS
    "character_namespace": 0,
    "include_subcategories": False,

    # GOOGLE SHEETS
    "spreadsheet_id": "1_HoY0r1ipBtTazZeEJ_NI4R8h5C0JRWaW6AIEr6bUA4",
    "sheet_name": "ACOTAR Characters",

    # OUTPUT
    "output_folder": "output/ACOTAR",
    "csv_filename": "acotar_characters.csv",

     # OUTPUT
        "output_folder": "output/ACOTAR",
        "preview_file": "output/ACOTAR/acotar_preview.csv",
        "extracted_file": "output/ACOTAR/acotar_preview_extracted.csv",
        "map_characters_file": "output/ACOTAR/acotar_preview_mappedchar.csv",
    

    # IMPORT BEHAVIOR
    "dry_run": True,
    "overwrite_existing": False,
}