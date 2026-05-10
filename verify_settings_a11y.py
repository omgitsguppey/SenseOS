from playwright.sync_api import sync_playwright

def verify_a11y(page):
    # Navigate to app
    page.goto("http://localhost:5000")

    # Wait for the home screen to load
    page.wait_for_timeout(2000)

    # Click Settings icon in the dock (icon 4)
    page.mouse.click(615, 895)

    page.wait_for_timeout(2000)
    page.screenshot(path="settings_home.png")

    # Click privacy
    page.mouse.click(400, 300)
    page.wait_for_timeout(1000)

    page.screenshot(path="settings_view.png")

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            verify_a11y(page)
        finally:
            browser.close()
