#EDIT THIS ACCORDING TO YOUR NEEDS

MANGA_LIST = [
    {
        "name": "Lookism",
        "cover_image": "https://storage.hivetoon.com/public//upload/2024/11/20/cover_1732134283117.webp",
        "sources": [
            {
                "site_name": "Hive Scans",
                "url": "https://hivetoons.org/series/lookism",
                "scraper_type": "playwright",
                "actions": [
                    { "type": "click", "selector": "button[data-key=\"chapters\"]" }
                ],
                "selector": "div[data-slot=\"panel\"] a .text-sm"
            }
        ]
    },
    {
        "name": "Omniscient Reader's Viewpoint",
        "cover_image": "https://m.media-amazon.com/images/I/51u4nbOT8ML._SY445_SX342_.jpg",
        "sources": [
            {
                "site_name": "Flame Comics",
                "url": "https://flamecomics.xyz/series/2",
                "selector": ".mantine-ScrollArea-viewport a[href*=\"/series/\"]"
            },
            {
                "site_name": "Asura Scans",
                "url": "https://asuracomic.net/series/omniscient-readers-viewpoint-4903ce9f",
                "selector": "a[href*=\"/chapter/\"] h3.text-sm"
            }
        ]
    },
]