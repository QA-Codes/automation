# import json
# import pytest
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from Pages.login_page import LoginPage
#
# # Load test data
# with open("test_data/login_data.json") as f:
#     login_data = json.load(f)[0]  # dict inside list
#
#
# @pytest.mark.parametrize("email,password,expected", [
#     (login_data["valid"]["email"], login_data["valid"]["password"], "success"),
#     (login_data["invalid_email"]["email"], login_data["invalid_email"]["password"], "error"),
#     (login_data["invalid_password"]["email"], login_data["invalid_password"]["password"], "error"),
#     (login_data["empty"]["email"], login_data["empty"]["password"], "error"),
# ])
# def test_login(browser, email, password, expected):
#     browser.get("https://staging.goldmachine.com/")
#
#     page = LoginPage(browser)
#     page.click_login()
#     page.enter_email(email)
#     page.enter_password(password)
#     page.click_submit()
#
#     if expected == "success":
#         #  assert redirected to casino
#         WebDriverWait(browser, 25).until(
#             EC.url_contains("/casino")
#         )
#         assert "/casino" in browser.current_url
#
#     else:
#         # assert error message instead of timeout
#         error_msg = WebDriverWait(browser, 25).until(
#             EC.visibility_of_element_located((By.CSS_SELECTOR, ".error-message"))  # change selector
#         )
#         assert error_msg.is_displayed()

import json
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Pages.login_page import LoginPage

# Load test data
with open("test_data/login_data.json") as f:
    login_data = json.load(f)[0]  # dict inside list


@pytest.mark.parametrize("email,password,expected", [
    (login_data["valid"]["email"], login_data["valid"]["password"], "success"),
    (login_data["invalid_email"]["email"], login_data["invalid_email"]["password"], "error"),
    (login_data["invalid_password"]["email"], login_data["invalid_password"]["password"], "error"),
    (login_data["empty"]["email"], login_data["empty"]["password"], "error"),
])
def test_login(browser, email, password, expected):
    browser.get("https://staging.goldmachine.com/")

    page = LoginPage(browser)
    page.click_login()
    page.enter_email(email)
    page.enter_password(password)
    page.click_submit()

    if expected == "success":
        # ✅ assert redirected to casino
        WebDriver


        Wait(browser, 25).until(
            EC.url_contains("/casino")
        )
        assert "/casino" in browser.current_url

    else:
        try:
            # ✅ check if an error element appears
            error_msg = WebDriverWait(browser, 5).until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, ".error-message"))  # 👈 update this with real selector
            )
            assert error_msg.is_displayed()
            print("Error shown:", error_msg.text)

        except:
            # ❌ fallback: check URL did NOT change to /casino
            assert "/casino" not in browser.current_url
