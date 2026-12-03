from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.starbucks.com/gift")
    user =page.locator("[data-e2e ='dotComHamburgerNavMenuGift']")
    user.fill("thank_you")
    # get locator by name even we by ID for training only
    login_button = page.locator("[name='login-button']")
    login_button.click()

    current_url = page.url
    assert current_url == "https://www.starbucks.com/gift", "Login failed"
    if current_url == "https://www.starbucks.com/gift":
        print("Login successful")
    else:
        print("Login failed")

    print (f"Page URL: {current_url}")

    browser.close()