
// Google Sheets information
const SPREADSHEET_ID = "1fSUj5Ym2pzVX7eMACdre3311bza9OCOM";
const API_KEY = "AIzaSyCboItLw8poJtbUS5JY-1VzTutE3fpDn9A";
const RANGE = "Projects!A1:AW";

// Create the API URL
const url =
  `https://sheets.googleapis.com/v4/spreadsheets/${SPREADSHEET_ID}/values/${encodeURIComponent(RANGE)}?key=${API_KEY}`;

// Retrieve spreadsheet data
async function loadProjects() {
  try {
    const response = await fetch(url);

    if (!response.ok) {
      throw new Error(`Google Sheets error: ${response.status}`);
    }

    const data = await response.json();

    // First row contains column headers
    const rows = data.values || [];
    const projects = rows.slice(1);

    // Display projects on website
    const container = document.getElementById("projects-list");

    container.innerHTML = "";

    projects.forEach(project => {
      const [name, description, year] = project;

      const card = document.createElement("div");
      card.className = "project-card";

      const heading = document.createElement("h3");
      heading.textContent = name || "";

      const paragraph = document.createElement("p");
      paragraph.textContent = description || "";

      const date = document.createElement("span");
      date.textContent = year || "";

      card.append(heading, paragraph, date);
      container.appendChild(card);
    });

  } catch (error) {
    console.error("Unable to load projects:", error);
  }
}

// Run when page loads
document.addEventListener("DOMContentLoaded", loadProjects);
