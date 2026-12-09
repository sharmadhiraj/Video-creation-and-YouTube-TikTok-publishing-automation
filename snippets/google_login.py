"""Sign a Chrome profile into Google once; later runs reuse the saved session.

Flow: open myaccount.google.com. If it stays there, the profile is already signed in (the normal case after run 1).
Otherwise fill email, then password, then wait for myaccount.google.com. If a captcha, 2FA or "verify it's you"
page appears, the wait times out and we save a screenshot so you can see what Google asked for.
"""
import os
import time

from selenium_helpers import wait_for


def logged_in(driver):
    driver.get("https://myaccount.google.com/")
    return "myaccount.google.com" in driver.current_url  # signed-out users are redirected to accounts.google.com


def login(driver, screenshot="login-wait.png", timeout=30):
    if logged_in(driver):
        return True

    driver.get("https://accounts.google.com/")
    wait_for(driver, 'input[type="text"]').send_keys(os.environ["GOOGLE_EMAIL"] + "\n")
    wait_for(driver, 'input[type="password"]', click=True).send_keys(os.environ["GOOGLE_PASSWORD"] + "\n")

    started = time.time()
    while time.time() - started < timeout:
        if "myaccount.google.com" in driver.current_url:
            return True
        time.sleep(1)

    driver.save_screenshot(screenshot)  # shows the challenge Google put in the way
    return False
