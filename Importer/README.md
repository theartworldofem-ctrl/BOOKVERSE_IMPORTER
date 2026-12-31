

Run python main.py crescent_city
or 
python main.py acotar
etc.










To run the character importer, start by running importer.py

then run inspect_infobox.py to grab more info about the characters

then you'll run extraact_characters.py which ouputs
acotar_character_details.csv


then you run map_characters.py which creates the acotar_mapped_preview.csv

view this before running
map_to_sheets.csv
which uploads the data to the google sheets.

the google sheet you are writing data to must be published from the google sheet side and there must exist a google api key for your project

importer.py -> acotar_preview.csv
inspect_infobox.py -> acotar_preview.csv
extract_characters.py -> acotar_character_details.csv
map_characters.py -> acotar_mapped_preview.csv  (shows powers and book appearances separated by |)
map_to_sheets.py -> map_to_sheets.csv

delete pre-existing .csv files before re-running.

token.json is created by google api
Do not upload any credentials.json from api