"""The three helpers that make fragile UI automation tolerable."""
import time

from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait


def wait_for(driver, selector, *, xpath=False, click=False, timeout=15):
    """Wait for an element (never sleep blindly); optionally click it once clickable."""
    by = By.XPATH if xpath else By.CSS_SELECTOR
    element = WebDriverWait(driver, timeout).until((ec.element_to_be_clickable if click else ec.presence_of_element_located)((by, selector)))
    if click:
        element.click()
    return element


def paste_text(driver, selector, text):
    """Rich-text editors (YouTube Studio, TikTok) mishandle send_keys; fire a paste event instead."""
    element = wait_for(driver, selector, click=True)
    element.clear()
    driver.execute_script(
        """const data = new DataTransfer(); data.setData('text/plain', arguments[1]);
           arguments[0].dispatchEvent(new ClipboardEvent('paste', {clipboardData: data, bubbles: true, cancelable: true}));""",
        element, text,
    )
    time.sleep(0.3)


def type_slowly(element, text):
    """Fallback when paste is rejected: backspace what is there, then type char by char."""
    for _ in range(len(element.text)):
        element.send_keys(Keys.BACKSPACE)
    for char in text:
        element.send_keys(char)


def run_safe(name, fn):
    """Optional steps (category, related video...) must never block the upload."""
    try:
        fn()
        return True
    except Exception as error:
        print(f"[optional step failed] {name}: {error}")
        return False
