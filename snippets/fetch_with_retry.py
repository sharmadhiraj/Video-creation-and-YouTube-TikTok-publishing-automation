"""Fetch JSON or HTML politely: retry on errors, back off on 429, pause between calls."""
import re
import time

import requests
from bs4 import BeautifulSoup

MAX_ATTEMPTS = 5
http = requests.Session()
http.headers["User-Agent"] = "Mozilla/5.0"


def fetch_with_retry(url, as_json=False):
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            # never log API keys: these logs may end up in emails
            print("GET", re.sub(r"(key|token)=[^&]+", r"\1=***", url))
            response = http.get(url, timeout=20)
            if response.status_code == 429:
                time.sleep(30)
                continue
            response.raise_for_status()
            time.sleep(1)
            return response.json() if as_json else BeautifulSoup(response.content, "html.parser")
        except requests.RequestException as error:
            print(f"attempt {attempt}/{MAX_ATTEMPTS} failed: {error}")
            time.sleep(15)
    raise RuntimeError(f"gave up on {url}")
