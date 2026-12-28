async def test_element_is_present(btk):
    await btk.goto("https://webscraper.io/test-sites/e-commerce/allinone/product/60")

    assert await btk.element_is_present(selector='[itemprop="price"]', timeout=5)
