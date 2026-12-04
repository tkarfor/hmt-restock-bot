import os
import urllib.parse
import requests
from bs4 import BeautifulSoup

PHONE_NUMBER = os.environ["PHONE_NUMBER"]
API_KEY = os.environ["API_KEY"]

URLS_TO_WATCH = [
    "https://hmtwatches.in...",    # Replace with your exact HMT watch URL
    "https://hmtwatches.store...", # Replace with your exact HMT store URL
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

def send_whatsapp_alert(message):
    encoded_msg = urllib.parse.quote(message)
    url = f"https://callmebot.com{PHONE_NUMBER}&text={encoded_msg}&apikey={API_KEY}"
    requests.get(url, timeout=10)

def check_stock(url):
    try:
        response = requests.get(url, headers=HEADERS, timeout=15)
        if response.status_code != 200:
            return False
        soup = BeautifulSoup(response.text, "html.parser")
        page_text = soup.get_text(" ", strip=True).lower()

        out_of_stock = any(p in page_text for p in ["out of stock", "sold out", "notify me"])
        in_stock = any(p in page_text for p in ["add to cart", "buy now"])
        return in_stock and not out_of_stock
    except Exception as e:
        print(f"Error checking {url}: {e}")
        return False

for url in URLS_TO_WATCH:
    if check_stock(url):
        send_whatsapp_alert(f"🚨 HMT RESTOCK ALERT!\n\nBack in stock:\n{url}")
