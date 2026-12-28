import asyncio

from browser_toolkit.types import Request


async def test_network_requests(btk):
    await btk.goto("https://scrapingtest.com/ecommerce/pagination")
    await asyncio.sleep(5)

    all_requests = await btk.get_network_requests()

    assert all_requests
    assert all(isinstance(request, Request) for request in all_requests)
