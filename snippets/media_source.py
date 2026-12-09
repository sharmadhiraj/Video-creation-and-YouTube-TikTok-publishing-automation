"""Footage and music are just files. Pick one at random from a folder, or download one from any API/site you are allowed to use."""
import random
import shutil
from pathlib import Path

import requests


def pick_random(folder, patterns=("*.mp4", "*.mp3"), copy_to=None):
    files = [path for pattern in patterns for path in Path(folder).glob(pattern)]
    choice = random.choice(files)
    if copy_to:
        shutil.copy(choice, copy_to)  # work on a copy so the library stays untouched
    return choice


def download(url, path):
    """Stream to disk so large videos do not sit in memory. Pair with fetch_with_retry for the API call that finds the URL."""
    with requests.get(url, stream=True, timeout=30) as response:
        response.raise_for_status()
        with open(path, "wb") as file:
            for chunk in response.iter_content(8192):
                file.write(chunk)
