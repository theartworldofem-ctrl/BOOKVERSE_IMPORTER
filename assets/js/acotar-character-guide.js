
const GOOGLE_SHEETS_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vT7KTBL9-gya5DMBOjFQrULae85Tx7ci3FhLtwZoBK3R3lE9uWqVGpXwk-_sxsQ_RaVzykD9oimltl6/pub?gid=1763045613&single=true&output=csv";

const CHARACTER_FIELDS = [
    "Eye Color",
    "Hair Color",
    "Skin Color",
    "Species",
    "Family",
    "Relations"
];


// ---------------------------------
// CSV PARSER
// ---------------------------------

function parseCSV(csv) {
    const rows = [];
    let row = [];
    let value = "";
    let insideQuotes = false;

    for (let i = 0; i < csv.length; i++) {
        const char = csv[i];
        const nextChar = csv[i + 1];

        if (char === '"') {
            if (insideQuotes && nextChar === '"') {
                value += '"';
                i++;
            } else {
                insideQuotes = !insideQuotes;
            }
        } else if (char === "," && !insideQuotes) {
            row.push(value);
            value = "";
        } else if (
            (char === "\n" || char === "\r") &&
            !insideQuotes
        ) {
            if (char === "\r" && nextChar === "\n") {
                i++;
            }

            row.push(value);
            rows.push(row);

            row = [];
            value = "";
        } else {
            value += char;
        }
    }

    if (value.length > 0 || row.length > 0) {
        row.push(value);
        rows.push(row);
    }

    if (!rows.length) return [];

    const headers = rows[0].map(header =>
        header.replace(/^\uFEFF/, "").trim()
    );

    return rows.slice(1)
        .filter(row => row.some(cell => cell.trim() !== ""))
        .map(row => {
            const character = {};

            headers.forEach((header, index) => {
                character[header] = row[index] || "";
            });

            return character;
        });
}


// ---------------------------------
// LOAD CHARACTER DATA
// ---------------------------------

async function loadCharacters() {
    const status = document.getElementById("character-status");

    try {
        status.textContent = "Loading characters...";

        const response = await fetch(GOOGLE_SHEETS_URL);

        if (!response.ok) {
            throw new Error("Unable to retrieve character data.");
        }

        const csv = await response.text();

        // const characters = parseCSV(csv);

        // displayCharacters(characters);

        const allCharacters = parseCSV(csv);

        // Only include characters from Prythian
        const characters = allCharacters.filter(character => {
            return character["World"]
                .toLowerCase()
                .includes("prythian");
        });

        displayCharacters(characters);

        status.textContent =
            `${characters.length} characters loaded.`;

        status.textContent =
            `${characters.length} characters loaded.`;

        console.log("Characters loaded:", characters);

    } catch (error) {
        console.error("Character loading error:", error);

        status.textContent = "Unable to load characters.";
    }
}


// ---------------------------------
// DISPLAY CHARACTER CARDS
// ---------------------------------

function displayCharacters(characters) {
    const grid = document.getElementById("character-grid");

    grid.replaceChildren();

    characters.forEach(character => {
        const name = character["Character Name"];

        if (!name) return;

        // Create card
        const card = document.createElement("article");
        card.className = "character-card";

        // Create clickable button
        const button = document.createElement("button");
        button.className = "character-card-button";
        button.type = "button";
        button.setAttribute("aria-expanded", "false");

        // Character image
        const imageURL = character["Image Link"];

        if (imageURL) {
            try {
                const url = new URL(imageURL);

                if (
                    url.protocol === "https:" ||
                    url.protocol === "http:"
                ) {
                    const image = document.createElement("img");

                    image.src = url.href;
                    image.alt = name;
                    image.loading = "lazy";

                    button.appendChild(image);
                }
            } catch {
                console.warn("Invalid image URL for:", name);
            }
        }

        // Character name
        const heading = document.createElement("h2");
        heading.textContent = name;

        button.appendChild(heading);

        // Expandable details
        const details = document.createElement("div");
        details.className = "character-details";
        details.hidden = true;

        CHARACTER_FIELDS.forEach(field => {
            const value = character[field];

            if (!value) return;

            const paragraph = document.createElement("p");

            const label = document.createElement("strong");
            label.textContent = field + ": ";

            paragraph.appendChild(label);
            paragraph.appendChild(
                document.createTextNode(value)
            );

            details.appendChild(paragraph);
        });

        // Expand/collapse card
        button.addEventListener("click", () => {
            const expanded =
                button.getAttribute("aria-expanded") === "true";

            button.setAttribute(
                "aria-expanded",
                String(!expanded)
            );

            details.hidden = expanded;

            card.classList.toggle("expanded", !expanded);
        });

        card.appendChild(button);
        card.appendChild(details);

        grid.appendChild(card);
    });
}


// ---------------------------------
// START CHARACTER GUIDE
// ---------------------------------

loadCharacters();
