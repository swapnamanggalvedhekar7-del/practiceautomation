import pytest
from playwright.sync_api import sync_playwright
from pages import practice_test_table_page, practice_test_login_page
import os
from datetime import datetime

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

os.makedirs("screenshots", exist_ok=True)
os.makedirs("videos", exist_ok=True)

@pytest.fixture(scope="session")
def launch_browser():
    with sync_playwright() as p:
        browser = p.firefox.launch(headless=True)
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def browser_page(launch_browser,request):
    context = launch_browser.new_context(record_video_dir="videos/")
    page = context.new_page()
    yield page
    page.close()
    context.close()
    if request.node.rep_call.failed:
        page.video.save_as(
            f"videos/{request.node.name}_{timestamp}.webm"
        )

@pytest.fixture(scope="function")
def table_page(browser_page):
    return practice_test_table_page.PracticeTestTablePage(browser_page)

@pytest.fixture(scope="function")
def login_page(browser_page):
    return practice_test_login_page.Loginpage(browser_page)

os.makedirs("screenshots", exist_ok=True)

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call":
        setattr(item, "rep_call", rep)

        if rep.failed:
            page = item.funcargs.get("browser_page")

            if page:
                page.screenshot(
                    path=f"screenshots/{item.name}_{timestamp}.png",
                    full_page=True
                )

