from pathlib import Path

import pytest


async def test_auto_wait(btk):
    await btk.change_wait_time(range_time=(0, 1))

    await btk.goto("https://webscraper.io/test-sites/e-commerce/allinone/product/60")

    await btk.change_wait_time(range_time=(5, 5))

    await btk.goto("https://webscraper.io/test-sites/e-commerce/allinone/product/61")
    assert True


async def test_screenshot_exception(btk, tmp_path: Path):
    await btk.goto("https://webscraper.io/test-sites/e-commerce/allinone/product/60")

    await btk.change_screenshot_directory(screenshot_directory=str(tmp_path))

    # Each toolkit raises its own exception type
    with pytest.raises(Exception):
        await btk.click(selector="Fake")

    assert list(tmp_path.glob("*_exeption.jpeg"))
