# Local Manga Release Tracker

A personal, locally-hosted web application to track the latest chapter releases of your favorite manga and manhwa. This tool features a clean, modern interface with live search, chapter progress tracking, and advanced scraping capabilities for both static and dynamic websites.

## Features

-   **Centralized Dashboard:** View all your tracked manga in a clean, two-column layout with cover art.
-   **Live Search Filter:** Instantly find the manga you're looking for by typing in the search bar.
-   **Advanced Scraping:**
    -   Uses `requests` for fast scraping of simple, static websites.
    -   Integrates `Playwright` to handle complex, JavaScript-heavy websites that require user interaction (like clicking buttons) to load chapter lists.
-   **Granular Updates:** Check for new chapters globally, per-manga, or per-individual source.
-   **Chapter Progress Tracking:** Keep track of the last chapter you've read for each series with a simple number input.
-   **Personal Notes:** A dedicated text area for miscellaneous notes on each manga.
-   **Import & Export:** Backup your chapter progress and notes to a JSON file and import it later. Never lose your data!
-   **Easy Configuration:** All manga data is managed in a single, easy-to-edit Python file (`manga_data.py`).

## Setup and Installation

Follow these steps to get the Manga Tracker running on your local machine.

### Prerequisites

-   Python 3.7 or higher installed on your system.
-   `pip` (Python's package installer).

### Instructions

1.  **Clone the Repository:**
    ```bash
    git clone https://github.com/your-username/koshin-track.git
    cd koshin-track
    ```

2.  **Create and Activate a Virtual Environment:**
    This is a crucial step to keep the project's dependencies isolated.
    ```bash
    # For Windows
    python -m venv venv
    .\venv\Scripts\activate

    # For macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install Python Dependencies:**
    Install all required packages from the `requirements.txt` file.
    ```bash
    pip install -r requirements.txt
    ```

4.  **Install Playwright Browsers:**
    Playwright needs to download browser binaries for its automation. This is a one-time setup command.
    ```bash
    playwright install
    ```

5.  **Run the Application:**
    Start the local Flask web server.
    ```bash
    python app.py
    ```

6.  **Access the Tracker:**
    Open your web browser and navigate to `http://127.0.0.1:5001`. Your tracker is now ready to use!

## Configuration: How to Add Your Manga

All of your manga are configured in the `manga_data.py` file. This file contains a Python list called `MANGA_LIST`, where each item represents one manga.

### Structure of a Manga Entry

Here is an example of a single manga entry with all possible attributes explained:

```python
{
    "name": "Lookism",
    "cover_image": "images/lookism-cover.jpg",
    "sources": [
        {
            "site_name": "Hive Scans",
            "url": "https://hivetoons.org/series/lookism",
            "scraper_type": "playwright",
            "actions": [
                { "type": "click", "selector": "button[data-key='chapters']" }
            ],
            "selector": "div[data-slot='panel'] a .text-sm"
        }
    ]
}
```

### Attribute Breakdown

-   `name` (String): The display name of the manga.
-   `cover_image` (String): The URL or local path for the cover art.
    -   **Web URL:** Use the full URL (e.g., `"https://example.com/cover.jpg"`).
    -   **Local File:** Place the image in the `static/images/` directory and use the relative path (e.g., `"images/my-cover.png"`).

-   `sources` (List of Dictionaries): A list of websites to scrape for this manga. Each source is a dictionary with the following keys:
    -   `site_name` (String): The display name for the website (e.g., "Asura Scans").
    -   `url` (String): The direct URL to the manga's chapter list page.
    -   `selector` (String): The CSS Selector that uniquely identifies the **latest chapter's title**.
    -   `scraper_type` (String, Optional): Specify the scraping engine.
        -   Defaults to `"requests"` if omitted (fast, for simple sites).
        -   Set to `"playwright"` for complex, dynamic sites that load content with JavaScript.
    -   `actions` (List of Dictionaries, Optional): Only used when `scraper_type` is `"playwright"`. This tells the scraper to perform actions before looking for the selector.
        -   **Example Action**: `{ "type": "click", "selector": "button#chapters-tab" }` tells Playwright to click the element matching that selector.

### Finding CSS Selectors

Finding the correct CSS Selector is the most critical part of configuring a new source. It requires a bit of investigation using your browser's Developer Tools (Right-Click -> Inspect).

For a detailed guide and a collection of working examples for popular sites (Asura Scans, Flame Comics, etc.), please see our **[Selector Examples Guide](SELECTOR_EXAMPLES.md)**. This guide will show you the exact configurations needed for different types of websites.

## AI-Assisted Development

This project was developed with the assistance of an AI language model. The core logic, application structure, frontend code, and debugging were created and refined through a collaborative process between the developer and the AI.

## License

This project is licensed under the MIT License. See the `LICENSE` file for more details.