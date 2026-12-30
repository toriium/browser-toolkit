URL = "https://webscraper.io/test-sites/e-commerce/allinone/product/60"


async def test_page_data(btk):
    await btk.goto(URL)

    assert await btk.current_url == URL
    assert await btk.title
    assert "Asus VivoBook" in await btk.page_source
    assert "$" in await btk.get_text(selector='[itemprop="price"]')


async def test_element_position(btk):
    await btk.goto(URL)

    element = await btk.query(selector='[itemprop="price"]')
    position = await element.get_position()

    assert position.width > 0
    assert position.height > 0
