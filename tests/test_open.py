import pytest


async def test_close_browser(btk):
    await btk.goto("https://webscraper.io/test-sites/e-commerce/allinone/product/545")

    await btk.close_browser()

    with pytest.raises(Exception):
        await btk.goto("https://webscraper.io/test-sites/e-commerce/allinone/product/545")
