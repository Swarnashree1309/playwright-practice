'''from playwright.sync_api import Page, expect

def test_title(page: Page):
    page.goto("https://playwright.dev")
    expect(page).to_have_title("Fast and reliable end-to-end testing for modern web apps | Playwright")
'''

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b = p.chromium.launch(headless=False)
    page = b.new_page()
    page.goto("https://www.saucedemo.com")
    page.wait_for_timeout(30000)
    b.close()