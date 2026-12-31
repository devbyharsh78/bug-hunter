import os
from pathlib import Path

import pytest
from selenium import webdriver

from pages.login_page import LoginPage


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--incognito")  # avoids Chrome password popups
    options.add_argument("--window-size=1366,900")
    if os.getenv("CI"):
        options.add_argument("--headless=new")
    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(5)
    yield browser
    browser.quit()


@pytest.fixture
def login_as(driver):
    def _login(username):
        LoginPage(driver).open().login(username)
        return driver
    return _login


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    yield
    # Save a screenshot whenever a test (or a known bug) fails
    if call.when == "call" and call.excinfo and "driver" in item.funcargs:
        Path("screenshots").mkdir(exist_ok=True)
        name = "".join(c if c.isalnum() else "_" for c in item.name)
        item.funcargs["driver"].save_screenshot(f"screenshots/{name}.png")
