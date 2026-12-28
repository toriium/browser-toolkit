async def test_scroll_to_element(btk):
    await btk.goto("https://webscraper.io/test-sites/e-commerce/allinone/product/60")

    await btk.scroll_to_element(selector="footer")
