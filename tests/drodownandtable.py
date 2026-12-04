import time

from playwright.sync_api import sync_playwright, expect

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://practicetestautomation.com/practice-test-table/")
    expect(page.get_by_role("listbox",name="Minimum enrollments")).to_be_visible()
    expect(page.get_by_role("listbox",name="Minimum enrollments")).to_contain_text("Any")
    #expect(page.get_by_role("listbox", name="Minimum enrollments")).to_be_clickable()
    page.get_by_role("listbox", name="Minimum enrollments").click()
    dropdownmenu = page.locator("ul.dropdown-menu")
    all_texts = dropdownmenu.all_inner_texts()
    page.locator("#enrollDropdown [data-value='10000']").click()
    page.screenshot(path="./screenshot.png",full_page=True)
    time.sleep(5)
