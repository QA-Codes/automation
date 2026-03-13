import uuid
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Pages.signup_page import SignupPage


def _unique_email():
    """Generate a unique email for every signup attempt"""
    return f"test_{uuid.uuid4().hex[:8]}@example.com"



# Load test data
import json
with open("test_data/signup_data.json") as f:
    signup_data = json.load(f)

@pytest.mark.parametrize("email,password,confirm_password,check_terms,check_age,expected", [
    (
        _unique_email() if case["email"] == "<unique>" else case["email"],
        case["password"],
        case["confirm_password"],
        case["check_terms"],
        case["check_age"],
        case["expected"]
    ) for case in signup_data
])
def test_signup(browser, email, password, confirm_password, check_terms, check_age, expected):
    browser.get("https://staging.goldmachine.com/")

    page = SignupPage(browser)
    page.click_signup()
    page.enter_email(email)
    page.enter_password(password)
    page.enter_confirm_password(confirm_password)
    if check_terms:
        page.accept_terms()
    if check_age:
        page.confirm_age()
    page.click_submit()

    if expected == "success":
        WebDriverWait(browser, 30).until(EC.url_contains("/casino"))
        assert "/casino" in browser.current_url
    else:
        # Wait for error message (update selector as needed)
        error_msg = WebDriverWait(browser, 10).until(
            EC.visibility_of_element_located(("css selector", ".error-message"))
        )
        assert error_msg.is_displayed()
        assert expected.lower() in error_msg.text.lower()
