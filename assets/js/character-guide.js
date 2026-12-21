
const GOOGLE_SHEETS_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vT7KTBL9-gya5DMBOjFQrULae85Tx7ci3FhLtwZoBK3R3lE9uWqVGpXwk-_sxsQ_RaVzykD9oimltl6/pub?gid=1763045613&single=true&output=csv";

const CHARACTER_FIELDS = [
    "Eye Color",
    "Hair Color",
    "Skin Color",
    "Species",
    "Family",
    "Relations"
];

async function loadCharacters() {
    const grid = document.getElementById("character-grid");
    const status = document.getElementById("character-status");

    try {
        const response = await fetch(GOOGLE_SHEETS_URL);

        if (!response.ok) {
            throw new Error("Unable to retrieve character data.");
        }

        const csv = await response.text();

        // We'll add the CSV parsing and card display functions next.
        console.log(csv);

    } catch (error) {
        console.error("Character loading error:", error);
        status.textContent = "Unable to load characters.";
    }
}

loadCharacters();
