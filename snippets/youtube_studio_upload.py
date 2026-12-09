"""Sketch of the YouTube Studio upload flow. Selectors are English-UI and WILL drift: re-inspect them (see docs/caveats.md)."""
from pathlib import Path

from selenium.webdriver import ActionChains
from selenium.webdriver.common.keys import Keys

from selenium_helpers import paste_text, run_safe, wait_for

NEXT = 'button[aria-label="Next"]'


def wait_progress(driver, label, timeout):
    wait_for(driver, f"//span[contains(@class,'progress-label') and contains(normalize-space(),'{label}')]", xpath=True, timeout=timeout)


def upload(driver, channel_id, video, title, description, category_id="CREATOR_VIDEO_CATEGORY_EDUCATION"):
    driver.get(f"https://studio.youtube.com/channel/{channel_id}/videos/upload")
    wait_for(driver, '[aria-label="Create"]', click=True)
    wait_for(driver, '[test-id="upload"]', click=True)
    wait_for(driver, 'input[type="file"]').send_keys(str(Path(video).resolve()))  # no file dialog needed
    wait_progress(driver, "Upload", 30)
    wait_progress(driver, "Checks", 600)  # copyright/visibility checks can be slow

    paste_text(driver, '[aria-label^="Add a title"]', title)
    paste_text(driver, '[aria-label^="Tell viewers"]', description)
    wait_for(driver, 'tp-yt-paper-radio-button[name="VIDEO_MADE_FOR_KIDS_NOT_MFK"]', click=True)

    def category():
        wait_for(driver, '[aria-label="Show advanced settings"]', click=True)
        wait_for(driver, "ytcp-form-select#category ytcp-text-dropdown-trigger", click=True)
        wait_for(driver, f'tp-yt-paper-item[test-id="{category_id}"]', click=True)

    run_safe("category", category)

    wait_for(driver, NEXT, click=True)
    def related():
        wait_for(driver, 'button[aria-label="Add"]', click=True)
        wait_for(driver, "div.videos>ytcp-entity-card", click=True)
    if not run_safe("related video", related):
        ActionChains(driver).send_keys(Keys.ESCAPE).perform()  # close the half-open dialog

    wait_for(driver, NEXT, click=True)
    wait_for(driver, NEXT, click=True)
    wait_for(driver, 'tp-yt-paper-radio-button[name="PUBLIC"]', click=True)
    wait_for(driver, 'button[aria-label="Publish"]', click=True)
    return wait_for(driver, "#share-url", timeout=30).get_attribute("href").split("?")[0]
