import asyncio
import functools
import inspect
from abc import ABC, abstractmethod
from datetime import datetime
from random import uniform
from typing import Self, Any

from browser_toolkit.types import Cookie, BoundingBox, Request





class BaseWebElement(ABC):
    """Base class for web elements"""

    @abstractmethod
    async def get_text(self) -> str:
        """
        Gets the text from the element

        :return: str - text of the element
        """

    @abstractmethod
    async def get_attribute(self, attribute: str) -> str | None:
        """
        Gets the attribute from the element

        :param attribute: string - attribute name
        :return: str - attribute of the element
        """
        pass

    @abstractmethod
    async def get_position(self) -> BoundingBox:
        """
        Gets the position of the element

        :return: BoundingBox - position of the element
        """
        pass


    @abstractmethod
    async def click(self, hold_time: int = 0) -> None:
        """
        Clicks the element

        :param hold_time: int - time to keep the mouse button pressed in seconds (default: 0)
        :return:
        """
        pass

    @abstractmethod
    async def click_js(self) -> None:
        """
        Clicks the element using JavaScript

        :return:
        """
        pass

    @abstractmethod
    async def type(self, text: str, interval: float | int = 0, clear_before: bool = False) -> None:
        """
        Fills the element with the text

        :param text: string - text to fill
        :param interval: float or int - time to wait in seconds between each character
        :param clear_before: bool - whether to clear the field before filling
        :return:
        """
        pass

    @abstractmethod
    async def clear(self) -> None:
        """
        Clears the element

        :return:
        """
        pass

    @abstractmethod
    async def query(self, selector: str) -> Self | None:
        """
        Queries the web_element and returns the first element matching the selector.
        :param selector:
        :return:
        """
        pass

    @abstractmethod
    async def query_all(self, selector: str) -> list[Self]:
        """
        Queries the web_element and returns all elements matching the selector.
        :param selector:
        :return:
        """
        pass


def now_str() -> str:
    return datetime.now().strftime("%Y-%m-%dT%H-%M-%S")


def main_decorator(func):
    @functools.wraps(func)
    async def wrapper(self: "BaseBrowserToolkit", *args, **kwargs):
        has_screenshot = isinstance(self._screenshot_directory, str)
        actions_names = [
            # "goto",
            "click",
            "click_js",
            "type",
            "clear",
            "scroll_to_element",
            "scroll_to_top",
            "scroll_to_bottom",
            "reload",
            "hard_reload",
        ]
        func_name = func.__name__

        # Ignore save_screenshot
        if func_name == "save_screenshot":
            return await func(self, *args, **kwargs)

        # Waits a random time before executing the function
        sleep_time = uniform(*self._wait_time_range)
        if func_name in actions_names or func_name == "goto":
            await asyncio.sleep(sleep_time)

        # Takes screenshot before executing the function
        if func_name in actions_names and has_screenshot:
            file_path = f"{self._screenshot_directory}/{now_str()}_{func_name}.jpeg"
            await self.save_screenshot(file_path=file_path)

        # Executes the function and catches exceptions to take a screenshot if it fails
        try:
            return await func(self, *args, **kwargs)
        except Exception as e:
            if has_screenshot:
                file_path = f"{self._screenshot_directory}/{now_str()}_exeption.jpeg"
                await self.save_screenshot(file_path=file_path)
            raise e

    return wrapper


class AutoDecorate:
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        for attr_name, attr_value in cls.__dict__.items():
            if inspect.iscoroutinefunction(attr_value):
                setattr(cls, attr_name, main_decorator(attr_value))


class BaseBrowserToolkit(ABC, AutoDecorate):
    _wait_time_range = (0, 0)
    _screenshot_directory: str | None = None

    # def __init__(self, browser):
    #     self.browser = browser

    # --------------------------- START decorators ---------------------------
    async def change_wait_time(self, range_time: tuple = (0, 0)):
        first, last = range_time

        if not (first >= 0 and last >= first):
            raise ValueError(f"range_time must be a tuple with positive values")

        self._wait_time_range = range_time

    async def change_screenshot_directory(self, screenshot_directory: str):
        self._screenshot_directory = screenshot_directory

    # --------------------------- END decorators ---------------------------

    # --------------------------- START session management ---------------------------
    @abstractmethod
    async def close_page(self) -> None:
        """
        Closes the current browser tab | Page
        :return:
        """

    @abstractmethod
    async def close_browser(self) -> None:
        """
        Closes the browser process and all its pages
        :return:
        """
        pass

    # --------------------------- END session management ---------------------------

    # --------------------------- START selectors ---------------------------
    @abstractmethod
    async def query(self, selector: str) -> BaseWebElement | None:
        """
        Queries the page and returns the first element matching the selector.
        :param selector:
        :return: BaseWebElement | None
        """
        pass

    @abstractmethod
    async def query_all(self, selector: str) -> list[BaseWebElement]:
        """
        Queries the page and returns all elements matching the selector.
        :param selector: str
        :return: list[BaseWebElement]
        """
        pass

    # --------------------------- END selectors ---------------------------

    # --------------------------- START Actions ---------------------------
    @abstractmethod
    async def goto(self, url: str, timeout: int = 30) -> None:
        """
        Navigates to URL

        :param url: url to navigate to
        :param timeout: maximum time to wait for the page to load in seconds
        :return:
        """

        pass

    @abstractmethod
    async def click(self, selector: str, hold_time: int = 0) -> None:
        """
        Clicks the element matching the selector

        :param selector: string - CSS selector or XPath
        :param hold_time: int - time to keep the mouse button pressed in seconds (default: 0)
        :return:
        """
        pass

    @abstractmethod
    async def click_js(self, selector: str) -> None:
        """
        Clicks the element matching the selector using JavaScript

        :param selector: string - CSS selector or XPath
        :return:
        """
        pass

    @abstractmethod
    async def type(self, text: str, selector: str,interval: float | int = 0, clear_before: bool = False) -> None:
        """
        Fills the element matching the selector with the text

        :param text: string - text to fill
        :param selector: string - CSS selector or XPath
        :param interval: float or int - time to wait in seconds between each character
        :param clear_before: bool - whether to clear the field before filling
        :return:
        """
        pass

    @abstractmethod
    async def clear(self, selector: str) -> None:
        """
        Clears the element matching the selector

        :param selector: string - CSS selector or XPath
        :return:
        """
        pass

    @abstractmethod
    async def scroll_to_element(self, selector: str) -> None:
        """
        Scrolls to the element matching the selector

        :param selector: string - CSS selector or XPath
        :return:
        """
        pass

    @abstractmethod
    async def scroll_to_top(self) -> None:
        """
        Scrolls to the top of the page

        :return:
        """
        pass

    @abstractmethod
    async def scroll_to_bottom(self) -> None:
        """
        Scrolls to the bottom of the page

        :return:
        """
        pass

    @abstractmethod
    async def reload(self) -> None:
        """
        Reloads the page

        :return:
        """
        pass

    @abstractmethod
    async def hard_reload(self) -> None:
        """
        Hard reloads the page (ignoring cache)

        :return:
        """
        pass

    # --------------------------- END Actions ---------------------------

    # --------------------------- START page data ---------------------------
    @property
    @abstractmethod
    async def current_url(self) -> str:
        """
        Gets the current URL

        :return: str - current URL
        """
        pass

    @property
    @abstractmethod
    async def title(self) -> str:
        """
        Gets the page title

        :return: str - page title
        """
        pass

    @property
    @abstractmethod
    async def page_source(self) -> str:
        """
        Gets the page source

        :return: str - page source
        """
        pass

    @abstractmethod
    async def get_text(self, selector: str) -> str:
        """
        Gets the text from the element matching the selector

        :param selector: string - CSS selector or XPath
        :return: str - text of the element
        """

    @abstractmethod
    async def get_attribute(self, selector: str, attribute: str) -> str | None:
        """
        Gets the attribute from the element matching the selector

        :param selector: string - CSS selector or XPath
        :param attribute: string - attribute name
        :return: str - attribute of the element
        """
        pass

    @abstractmethod
    async def save_screenshot(self, file_path: str) -> None:
        """
        Takes a screenshot of the current page and saves it to the exception directory if it is set
        :param file_path:
        :return:
        """
        pass

    # --------------------------- END page data ---------------------------

    # --------------------------- START network ---------------------------
    @abstractmethod
    async def get_all_network_requests(self) -> list[Request]:
        """
        Get all network Requests
        :return:
        """
        pass

    async def get_network_request_filter(self, url: str) -> list[Request]:
        """
        Gets the network request matching the given URL

        :param url: string - URL to filter network requests
        :return: list[Request] - network requests matching the URL
        """
        all_requests = await self.get_all_network_requests()

        requests_matched = [] 
        for request in all_requests:
            if url in request.url:
                requests_matched.append(request)
        return requests_matched

    @abstractmethod
    async def get_network_response_body(self, request_id: str) -> str:
        """
        Gets the response body of the network request with the given request ID

        :param request_id: string - network request ID
        :return: str - response body of the network request
        """
        pass

    # --------------------------- END network ---------------------------

    # --------------------------- START scripts ---------------------------
    @abstractmethod
    async def execute_script(self, script: str) -> Any:
        """
        Executes the JavaScript script in the context of the current page

        :param script: string - JavaScript code to execute
        :return:
        """
        pass

    @abstractmethod
    async def execute_cdp_cmd(self, cmd: str, params: dict) -> Any:
        """
        Executes the Chrome DevTools Protocol command in the context of the current page

        :param cmd: string - CDP command to execute
        :param params: dict - parameters for the CDP command
        :return:
        """
        pass

    # --------------------------- END scripts ---------------------------

    # --------------------------- START wait ---------------------------
    @abstractmethod
    async def element_is_present(self, selector: str, timeout: int) -> bool:
        """
        Checks if the element matching the selector is present

        :param selector: string - CSS selector or XPath
        :param timeout: int - seconds to wait for the element
        :return: bool - whether the element is present
        """
        pass

    @abstractmethod
    async def element_is_visible(self, selector: str, timeout: int) -> bool:
        """
        Checks if the element matching the selector is visible

        :param selector: string - CSS selector or XPath
        :param timeout: int - seconds to wait for the element
        :return: bool - whether the element is visible
        """
        pass

    @abstractmethod
    async def element_is_invisible(self, selector: str, timeout: int) -> bool:
        """
        Checks if the element matching the selector is invisible

        :param selector: string - CSS selector or XPath
        :param timeout: int - seconds to wait for the element
        :return: bool - whether the element is invisible
        """
        pass

    @abstractmethod
    async def element_is_clickable(self, selector: str, timeout: int) -> bool:
        """
        Checks if the element matching the selector is clickable

        :param selector: string - CSS selector or XPath
        :param timeout: int - seconds to wait for the element
        :return: bool - whether the element is clickable
        """
        pass

    @abstractmethod
    async def text_is_present(self, text: str, selector: str, timeout: int) -> bool:
        """
        Checks if the text is present in the element matching the selector

        :param text: string - text to check
        :param selector: string - CSS selector or XPath
        :param timeout: int - seconds to wait for the element
        :return: bool - whether the text is present in the element
        """
        pass

    @abstractmethod
    async def alert_is_present(self, timeout: int, message: str) -> bool:
        """
        Checks if an alert is present

        :param timeout: int - seconds to wait for the alert
        :param message: str - alert message
        :return: bool - whether an alert is present
        """
        pass

    @abstractmethod
    async def page_is_loading(self, timeout: int) -> bool:
        """
        Checks if the page is ready

        :param timeout: int - seconds to wait for the page to be ready
        :return: bool - whether the page is ready
        """
        pass

    # --------------------------- END wait ---------------------------

    # --------------------------- START session data ---------------------------
    @abstractmethod
    async def get_all_cookies(self) -> list[Cookie]:
        """
        Gets all cookies
        :return: list[Cookie]
        """
        pass

    async def get_cookies_filter(
        self, name: str | None = None, domain: str | None = None, path: str | None = None
    ) -> list[Cookie]:
        """
        Gets cookies filtered by name, domain and path
        :param name:
        :param domain:
        :param path:
        :return:
        """
        cookies = await self.get_all_cookies()
        return [cookie for cookie in cookies if cookie.name == name]

    async def get_cookie_by_name(self, name: str) -> Cookie | None:
        """
        Gets a cookie by name

        :param name: string - name of the cookie
        :return: Cookie | None - cookie with the given name
        """
        cookies = await self.get_all_cookies()
        for cookie in cookies:
            if cookie.name == name:
                return cookie
        return None

    @abstractmethod
    async def add_cookie(self, cookie: Cookie) -> None:
        """
        Adds a cookie to the current session

        :param cookie: Cookie - cookie to add
        :return:
        """
        pass

    async def add_cookies(self, cookies: list[Cookie]) -> None:
        """
        Adds multiple cookies to the current session

        :param cookies: list[Cookie] - cookies to add
        :return:
        """
        for cookie in cookies:
            await self.add_cookie(cookie)

    @abstractmethod
    async def delete_all_cookies(self) -> None:
        """
        Deletes all cookies from the current session
        :return:
        """
        pass

    @abstractmethod
    async def delete_cookie_by_name(self, name: str) -> None:
        """
        Deletes a cookie by name

        :param name: string - name of the cookie to delete
        :return:
        """
        pass

    @abstractmethod
    async def delete_cookie_filter(
        self, name: str | None = None, domain: str | None = None, path: str | None = None
    ) -> None:
        """
        Deletes cookies by name, domain, and path

        :param name:
        :param domain:
        :param path:
        :return:
        """
        pass

    @abstractmethod
    async def get_all_local_storage(self) -> dict:
        """
        Gets all local storage
        :return: dict
        """
        pass

    async def get_local_storage(self, name: str) -> str | None:
        """
        Gets a local storage item value by name

        :param name:
        :return:
        """
        local_storage = await self.get_all_local_storage()
        return local_storage.get(name, None)

    async def set_local_storage(self, name: str, value: str) -> None:
        """
        Sets a local storage item

        :param name:
        :param value:
        :return:
        """
        script = f'localStorage.setItem("{name}", "{value}");'
        await self.execute_script(script)

    async def delete_all_local_storage(self) -> None:
        """
        Deletes all local storage items
        :return:
        """
        script = 'localStorage.clear();'
        await self.execute_script(script)

    async def delete_local_storage(self, name: str) -> None:
        """
        Deletes a local storage item by name

        :param name:
        :return:
        """
        script = f'localStorage.removeItem("{name}");'
        await self.execute_script(script)

    # --------------------------- END session data ---------------------------
