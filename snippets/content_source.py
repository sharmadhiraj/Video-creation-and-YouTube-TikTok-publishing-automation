"""The only app-specific part: where each video's text comes from. Swap this for anything.

An item is just {"text": ..., "credit": ...}. Quotes, facts, jokes, tips, headlines, word-of-the-day, trivia:
the rest of the pipeline never looks inside. This one reads a local JSON list and never repeats until it runs out.
"""
import json
import random
from pathlib import Path

ITEMS = Path("downloads/items.json")  # [{"text": "...", "credit": "..."}]
USED = Path("downloads/used.json")


def next_item():
    items = json.loads(ITEMS.read_text(encoding="utf-8"))
    used = set(json.loads(USED.read_text())) if USED.exists() else set()

    fresh = [item for item in items if item["text"] not in used] or items  # restart the cycle when exhausted
    if fresh is items:
        used.clear()

    item = random.choice(fresh)
    used.add(item["text"])
    USED.write_text(json.dumps(sorted(used)))
    return item


def title_and_description(item, brand, hashtags):
    return f"{item['text'][:70]} | {brand}", f"{item['text']}\n{item['credit']}\n\n{hashtags}"
