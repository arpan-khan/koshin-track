import requests

url = "https://hivetoons.org/series/lookism"
headers = {'User-Agent': 'Mozilla/5.0'}

print(f"Downloading {url}...")
response = requests.get(url, headers=headers)

# Save the raw HTML to a file
with open("output.html", "w", encoding="utf-8") as f:
    f.write(response.text)

print("Saved raw HTML to output.html. Open this file in your browser to see what the scraper sees.")