from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    # Launch Chromium browser (visible window)
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    
    # Navigate to a page
    page.goto("https://example.com")
    
    # Get the page title
    title = page.title()
    print(f"Page title: {title}")
    
    # Take a screenshot
    page.screenshot(path="screenshot.png")
    print("Screenshot saved!")
    
    browser.close()