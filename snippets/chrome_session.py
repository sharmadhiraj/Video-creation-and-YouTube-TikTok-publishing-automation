"""Run a real Chrome on a headless Linux server and drive it with Selenium, recording the screen.

Why this shape:
- Real Chrome + persistent --user-data-dir: you stay logged in between runs, fewer bot checks than headless drivers.
- Selenium attaches over the remote debugging port instead of launching the browser itself.
- Xvfb gives Chrome a (virtual) screen; ffmpeg x11grab records it, so you can watch what happened after a failure.
"""
import os
import socket
import subprocess
import time

from pyvirtualdisplay import Display
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

CHROME = "/usr/bin/google-chrome-stable"
PROFILE = "profile"


def free_port():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def start(recording="session.mp4"):
    display = Display(visible=False, size=(1920, 1080), backend="xvfb")
    display.start()  # sets $DISPLAY for child processes
    recorder = subprocess.Popen(
        ["ffmpeg", "-y", "-video_size", "1920x1080", "-framerate", "15", "-f", "x11grab",
         "-i", f"{os.environ['DISPLAY']}.0+0,0", "-vf", "format=yuv420p", recording],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    port = free_port()
    chrome = subprocess.Popen(
        [CHROME, f"--remote-debugging-port={port}", f"--user-data-dir={PROFILE}", "--window-size=1920,1080",
         "--lang=en-US", "--no-first-run", "--no-default-browser-check", "--no-sandbox"],  # --no-sandbox: needed as root
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    time.sleep(3)

    options = Options()
    options.add_experimental_option("debuggerAddress", f"127.0.0.1:{port}")
    driver = webdriver.Chrome(options=options)  # Selenium Manager fetches a matching chromedriver
    return driver, chrome, recorder, display


def stop(driver, chrome, recorder, display):
    driver.quit()
    chrome.terminate()
    recorder.terminate()  # SIGTERM lets ffmpeg finalize the mp4
    recorder.wait()
    display.stop()
