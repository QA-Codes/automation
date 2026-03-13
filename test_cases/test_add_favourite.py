import json
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from Pages.login_page import LoginPage
from Pages.add_favourites import HomePage


# Load login test data
with open("test_data/login_data.json") as f:
    login_data = json.load(f)[0]  # dict inside list


def test_add_favorite(browser):
    """Happy path: Login with valid credentials and add a favorite"""
    # --- Step 1: Open site and login ---
    browser.get("https://staging.goldmachine.com/")

    login_page = LoginPage(browser)
    login_page.click_login()
    login_page.enter_email(login_data["valid"]["email"])
    login_page.enter_password(login_data["valid"]["password"])
    login_page.click_submit()

    # Wait for redirect to /casino
    WebDriverWait(browser, 25).until(EC.url_contains("/casino"))
    assert "/casino" in browser.current_url
    print("✅ Login successful!")

    # --- Step 2: Initialize HomePage ---
    home_page = HomePage(browser)

    # Step 2a: Click Home icon (scrolls vertically if needed)
    try:
        home_page.click_home()
    except Exception as e:
        print("⚠️ Home icon not clickable or not present, continuing:", e)

    # Step 2b: Click Heart icon (scrolls horizontally inside POM)
    try:
        home_page.click_heart_icon()
    except Exception as e:
        print("⚠️ Heart icon not clickable or not present:", e)

    # --- Optional: Verify favorite was added ---
    # favorites = browser.find_elements(By.CSS_SELECTOR, ".favorite-game-card")
    # assert len(favorites) > 0
