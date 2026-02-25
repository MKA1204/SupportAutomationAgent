from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError
import time

BASE_URL = "http://localhost:8080"


def smooth_scroll(page, pixels=300, delay=0.005):
    for _ in range(0, pixels, 40):
        page.mouse.wheel(0, 40)
        time.sleep(delay)


def run_agent():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            slow_mo=250,  
            args=["--start-maximized"]
        )

        context = browser.new_context(viewport=None)
        page = context.new_page()

        try:
            # ==================================================
            # OPEN REGISTER PAGE
            # ==================================================
            print("\n🚀 Opening Register Page")
            page.goto(f"{BASE_URL}/register")
            time.sleep(0.5)

            smooth_scroll(page, 200)

            # ==================================================
            # REGISTER
            # ==================================================
            print("➡️ Filling registration form")

            page.locator("#name").scroll_into_view_if_needed()
            page.locator("#name").type("Lavanya", delay=60)
            time.sleep(0.3)

            page.locator("#email").scroll_into_view_if_needed()
            page.locator("#email").type("lavanya123@gmail.com", delay=50)
            time.sleep(0.3)

            page.locator("#password").scroll_into_view_if_needed()
            page.locator("#password").type("Abcd1234", delay=60)
            time.sleep(0.3)

            page.locator("#confirmPassword").scroll_into_view_if_needed()
            page.locator("#confirmPassword").type("Abcd1234", delay=60)
            time.sleep(0.5)

            smooth_scroll(page, 200)

            print("➡️ Clicking Create Account")
            page.get_by_role("button", name="Create Account").click()

            page.wait_for_selector("text=Choose a medicine")
            time.sleep(0.5)

            # ==================================================
            # DASHBOARD
            # ==================================================
            print("➡️ Selecting Medicine")

            smooth_scroll(page, 200)

            page.get_by_text("Choose a medicine").click()
            page.wait_for_selector("[role='listbox']")
            time.sleep(0.5)

            page.locator("[role='option']", has_text="Amoxicillin 500mg").first.click(force=True)
            time.sleep(0.5)

            print("➡️ Selecting Duration")

            page.get_by_text("Choose duration").click()
            page.wait_for_selector("[role='listbox']")
            time.sleep(0.5)

            page.locator("[role='option']", has_text="6 Months").first.click(force=True)
            time.sleep(0.5)

            smooth_scroll(page, 200)

            print("➡️ Clicking Generate Prediction")
            page.get_by_role("button", name="Generate Prediction").click()

            # ==================================================
            # RESULTS
            # ==================================================
            print("➡️ Waiting for AI forecast to load")

            page.wait_for_selector("text=Total Predicted", timeout=60000)
            time.sleep(1)

            smooth_scroll(page, 400)

            print("✅ Forecast successfully displayed!")
            print("Current URL:", page.url)

            page.screenshot(path="success_result.png")
            print("📸 Screenshot saved as success_result.png")

            input("\nPress ENTER to close browser...")

        except PlaywrightTimeoutError as e:
            print("\n⏰ Timeout Error:", e)
            print("Current URL:", page.url)
            page.screenshot(path="timeout_error.png")
            print("📸 Screenshot saved as timeout_error.png")

        except Exception as e:
            print("\n❌ Unexpected Error:", e)
            print("Current URL:", page.url)
            page.screenshot(path="unexpected_error.png")
            print("📸 Screenshot saved as unexpected_error.png")

        finally:
            browser.close()


if __name__ == "__main__":
    run_agent()
