import asyncio
import requests
from bs4 import BeautifulSoup
from playwright.async_api import async_playwright

def _scrape_with_requests(url, selector):
    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        element = soup.select_one(selector)
        return element.text.strip() if element else "Selector not found"
    except Exception as e:
        print(f"Request Error for {url}: {e}")
        return "Failed to fetch page"

async def _scrape_with_playwright(url, selector, actions=None):
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()
            await page.goto(url, wait_until='load', timeout=60000)
            
            if actions:
                for action in actions:
                    if action.get("type") == "click":
                        click_selector = action.get("selector")
                        await page.wait_for_selector(click_selector, state='visible', timeout=10000)
                        await page.click(click_selector)
            
            await page.wait_for_selector(selector, timeout=30000)
            
            content = await page.content()
            await browser.close()
            
            soup = BeautifulSoup(content, 'html.parser')
            element = soup.select_one(selector)
            return element.text.strip() if element else "Selector not found after wait"
    except Exception as e:
        print(f"Playwright Error for {url}: {e}")
        return "An error occurred with Playwright"

async def scrape_site(url, selector, actions=None, scraper_type='requests'):
    if scraper_type == 'playwright':
        return await _scrape_with_playwright(url, selector, actions)
    return _scrape_with_requests(url, selector)