import pytest

from browser_toolkit.types import Cookie


# Playwright rejects cookies whose optional fields are None
@pytest.mark.parametrize("btk", ["pydoll", "selenium"], indirect=True)
async def test_add_cookie(btk):
    await btk.goto("https://webscraper.io/test-sites/e-commerce/allinone/product/60")

    await btk.add_cookie(Cookie(name="btk", value="1", domain="webscraper.io", path="/"))

    cookies = await btk.get_all_cookies()
    assert any(cookie.name == "btk" and cookie.value == "1" for cookie in cookies)
