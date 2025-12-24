from playwright.sync_api import sync_playwright

def verify_changes():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Go to the local server
        page.goto("http://localhost:8080/index.html")

        # 1. Verify Icons are loading (check if images with src in ./images/icons are visible)
        # We'll check the first service card icon
        print("Checking first service icon...")
        icon = page.locator(".service-card img").first
        if icon.is_visible():
            src = icon.get_attribute("src")
            print(f"Icon visible, src: {src}")
            if "./images/icons/" in src:
                print("Icon path is correct.")
            else:
                print("Icon path is INCORRECT.")
        else:
            print("Icon NOT visible.")

        # 2. Verify Box Shadow on About Image
        print("Checking about image box-shadow...")
        about_img = page.locator(".about-image img")
        box_shadow = about_img.evaluate("el => getComputedStyle(el).boxShadow")
        print(f"Box shadow: {box_shadow}")

        # 3. Verify Smooth Scrolling (hard to verify programmatically without waiting, but we can check the style)
        print("Checking smooth scrolling...")
        html_scroll = page.locator("html").evaluate("el => getComputedStyle(el).scrollBehavior")
        print(f"Scroll behavior: {html_scroll}")

        # 4. Verify CTA Link
        print("Checking CTA button link...")
        # Check if clicking the button changes the hash
        page.locator("nav .cta-button").click()
        # Wait a bit for scroll/nav
        page.wait_for_timeout(1000)
        url = page.url
        print(f"Current URL after click: {url}")
        if "#contato" in url:
             print("CTA button correctly links to #contato")
        else:
             print("CTA button did NOT link to #contato")

        # Take a screenshot of the whole page (or relevant parts)
        page.screenshot(path="verification/verification.png", full_page=True)
        print("Screenshot saved to verification/verification.png")

        browser.close()

if __name__ == "__main__":
    verify_changes()
