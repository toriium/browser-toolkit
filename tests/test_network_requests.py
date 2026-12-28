import asyncio

from browser_toolkit.types import Request


async def test_network_requests(btk):
    await btk.goto("https://scrapingtest.com/ecommerce/pagination")
    await asyncio.sleep(5)

    all_requests = await btk.get_all_network_requests()

    assert all_requests
    assert all(isinstance(request, Request) for request in all_requests)


async def test_network_response_body(btk):
    url = "https://webscraper.io/test-sites/e-commerce/allinone/product/60"
    await btk.goto(url)

    all_requests = await btk.get_all_network_requests()
    page_request = next(request for request in all_requests if request.url == url)
    body = await btk.get_network_response_body(request_id=page_request.request_id)

    assert "Asus VivoBook" in body


async def test_network_request_filter(btk):
    url = "https://webscraper.io/test-sites/e-commerce/allinone/product/60"
    await btk.goto(url)

    requests = await btk.get_network_request_filter(url="allinone/product/60")

    assert any(request.url == url for request in requests)
    assert all("allinone/product/60" in request.url for request in requests)
