import asyncio
from pathlib import Path

import pytest
from playwright.async_api import TimeoutError

from browser_toolkit.create_browser.playwright import get_playwright_toolkit


async def test_auto_wait():
    btk = await get_playwright_toolkit()

    await btk.change_wait_time(range_time=(0, 1))

    await btk.goto("https://webscraper.io/test-sites/e-commerce/allinone/product/60")

    await btk.change_wait_time(range_time=(5, 5))

    await btk.goto("https://webscraper.io/test-sites/e-commerce/allinone/product/61")
    assert True


async def test_screenshot_exception(tmp_path: Path):
    btk = await get_playwright_toolkit()

    await btk.goto("https://webscraper.io/test-sites/e-commerce/allinone/product/60")

    await btk.change_screenshot_directory(screenshot_directory=str(tmp_path))

    with pytest.raises(TimeoutError):
        await btk.click(selector="Fake")

    assert list(tmp_path.glob("*_exeption.jpeg"))


if __name__ == "__main__":
    asyncio.run(test_screenshot_exception(tmp_path=Path("./screenshots")))
