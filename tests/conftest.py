from contextlib import asynccontextmanager

import pytest
from camoufox import AsyncCamoufox
from playwright.async_api import async_playwright
from pydoll.browser.chromium.chrome import Chrome
from selenium import webdriver

from browser_toolkit.camoufox import CamoufoxTollKit
from browser_toolkit.playwright import PlaywrightTollKit
from browser_toolkit.pydoll import PydollTollKit
from browser_toolkit.selenium import SeleniumToolKit


@asynccontextmanager
async def pydoll_toolkit():
    async with Chrome() as browser:
        page = await browser.start()
        await page.enable_network_events()
        yield PydollTollKit(browser=browser, page=page)


@asynccontextmanager
async def selenium_toolkit():
    options = webdriver.ChromeOptions()
    # Required by get_all_network_requests
    options.set_capability("goog:loggingPrefs", {"performance": "ALL"})
    driver = webdriver.Chrome(options=options)
    try:
        yield SeleniumToolKit(driver=driver)
    finally:
        driver.quit()


@asynccontextmanager
async def playwright_toolkit():
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch(headless=False)
        yield PlaywrightTollKit(browser=browser, page=await browser.new_page())


@asynccontextmanager
async def camoufox_toolkit():
    async with AsyncCamoufox() as browser:
        yield CamoufoxTollKit(browser=browser, page=await browser.new_page())


TOOLKITS = {
    "pydoll": pydoll_toolkit,
    "selenium": selenium_toolkit,
    "playwright": playwright_toolkit,
    "camoufox": camoufox_toolkit,
}


@pytest.fixture(params=TOOLKITS)
async def btk(request):
    """Runs the test once for each browser toolkit."""
    async with TOOLKITS[request.param]() as toolkit:
        yield toolkit
