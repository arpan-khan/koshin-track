# Manga Tracker: Source Configuration Examples

This file provides a list of working configurations for various websites. Copy and paste these examples into your `manga_data.py` file and adjust the `url` for the specific manga you want to track.

---

### Asura Scans

-   **Type:** Simple (uses `requests`)

```json
{
    "site_name": "Asura Scans",
    "url": "https://asuracomic.net/series/omniscient-readers-viewpoint-4903ce9f",
    "selector": "a[href*='/chapter/'] h3.text-sm"
}
```

---

### Flame Comics

-   **Type:** Simple (uses `requests`)

```json
{
    "site_name": "Flame Comics",
    "url": "https://flamecomics.xyz/series/2",
    "selector": ".mantine-ScrollArea-viewport a[href*='/series/']"
}
```

---

### Hive Scans

-   **Type:** Dynamic (uses `playwright`)

```json
{
    "site_name": "Hive Scans",
    "url": "https://hivetoons.org/series/lookism",
    "scraper_type": "playwright",
    "actions": [
        { "type": "click", "selector": "button[data-key='chapters']" }
    ],
    "selector": "div[data-slot='panel'] a .text-sm"
}
```