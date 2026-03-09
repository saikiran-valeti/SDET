from playwright.sync_api import sync_playwright
import os

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        file_path = "file://" + os.path.abspath("index.html")
        page.goto(file_path)

        # Wrong login test
        page.fill("#username", "wronguser")
        page.fill("#password", "wrongpass")
        page.click("#loginBtn")

        page.wait_for_timeout(1000)

        # Assertion
        error_visible = page.is_visible("#errorMsg")
        print("Error visible:", error_visible)

        browser.close()

run()