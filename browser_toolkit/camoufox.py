from camoufox import AsyncCamoufox
from playwright.async_api import Page

from browser_toolkit.playwright import PlaywrightTollKit


class CamoufoxTollKit(PlaywrightTollKit):
    def __init__(self, browser: AsyncCamoufox, page: Page, *args, **kwargs):
        super().__init__(browser=browser, page=page)
