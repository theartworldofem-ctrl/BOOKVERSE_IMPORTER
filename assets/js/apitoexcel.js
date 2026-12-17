
// Google Sheets information
const SHEET_ID = "1_HoY0r1ipBtTazZeEJ_NI4R8h5C0JRWaW6AIEr6bUA4";
const API_KEY = "AIzaSyCboItLw8poJtbUS5JY-1VzTutE3fpDn9A";
const RANGE = "'Characters'!A1:AW";

// Create the API URL
// const url =
//   `https://sheets.googleapis.com/v4/spreadsheets/${SPREADSHEET_ID}/values/${encodeURIComponent(RANGE)}?key=${API_KEY}`;
const url =
  `https://sheets.googleapis.com/v4/spreadsheets/${SHEET_ID}/values/${encodeURIComponent(RANGE)}?key=${API_KEY}`;




// Retrieve spreadsheet data
async function loadCharacters() {
  try {
    const response = await fetch(url);

    if (!response.ok) {
      throw new Error(`Google Sheets error: ${response.status}`);
    }

    const data = await response.json();


    const headers = data.values[0];

    const characters = data.values.slice(1).map(row => {
      return Object.fromEntries(
        headers.map((header, index) => [
          header,
          row[index] || ""
        ])
      );
    });


    // First row contains column headers
    const rows = data.values || [];
    console.log(rows)

    console.log(characters)

    // Display characters on website
    const container = document.getElementById("characterTable");

    container.innerHTML = "";


    characters.forEach(character => {
      console.log(character["Character Name"]);
      console.log(character["World"]);
    });

  } catch (error) {
    console.error("Unable to load Character Data:", error);

  }
}


// Run when page loads
document.addEventListener("DOMContentLoaded", loadCharacters);
