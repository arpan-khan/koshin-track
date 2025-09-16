import asyncio
from flask import Flask, render_template, jsonify
from manga_data import MANGA_LIST
from scraper import scrape_site

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html', mangas=MANGA_LIST)

@app.route('/check/<int:manga_id>/<int:source_id>')
def check_single_source(manga_id, source_id):
    if manga_id >= len(MANGA_LIST) or source_id >= len(MANGA_LIST[manga_id]['sources']):
        return jsonify({"error": "Manga or Source not found"}), 404

    source = MANGA_LIST[manga_id]['sources'][source_id]
    scraper_type = source.get('scraper_type', 'requests')
    actions = source.get('actions', None)
    
    latest_chapter = asyncio.run(scrape_site(source['url'], source['selector'], actions, scraper_type))
    
    result = {
        "site_name": source['site_name'],
        "latest_chapter": latest_chapter
    }
    
    return jsonify(result)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)