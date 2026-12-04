import playwright
import pytest
from playwright.sync_api import sync_playwright

from pages import practice_test_table_page, practice_test_login_page


@pytest.fixture(scope="session")
def launch_browser():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=True)
        yield browser
        browser.close()

@pytest.fixture(scope="function")
def browser_page(launch_browser):
    context = launch_browser.new_context()
    page = context.new_page()
    yield page
    page.close()
    context.close()

@pytest.fixture(scope="function")
def table_page(browser_page):
    return practice_test_table_page.PracticeTestTablePage(browser_page)

@pytest.fixture(scope="function")
def login_page(browser_page):
    return practice_test_login_page.Loginpage(browser_page)

