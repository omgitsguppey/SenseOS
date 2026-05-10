from playwright.sync_api import sync_playwright

def verify_a11y(page):
    # Navigate to app
    page.goto("http://localhost:5000")

    # Wait for the home screen to load
    page.wait_for_timeout(2000)

    # Click Photos icon
    page.mouse.click(460, 560)
    page.wait_for_timeout(2000)

    # Open options modal
    more_options_btn = page.locator('button[aria-label="More options"]')
    try:
        more_options_btn.wait_for(state="visible", timeout=3000)
        more_options_btn.click()
    except Exception as e:
        print("Could not find more options", e)

    page.wait_for_timeout(1000)
    page.screenshot(path="options_modal.png")

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            verify_a11y(page)
        finally:
            browser.close()
