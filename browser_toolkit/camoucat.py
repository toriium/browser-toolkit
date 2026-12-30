from camoucat import AsyncCamoucat
from playwright.async_api import Page

from browser_toolkit.playwright import PlaywrightTollKit


class CamoucatTollKit(PlaywrightTollKit):
    def __init__(self, browser: AsyncCamoucat, page: Page, *args, **kwargs):
        super().__init__(browser=browser, page=page)
