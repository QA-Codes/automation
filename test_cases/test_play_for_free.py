# import uuid
# import pytest
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# from Pages.play_for_free import PlayForFree
# from Pages.signup_page import SignupPage
#
# def _unique_email():
#     """Generate a unique email for each signup attempt"""
#     return f"test_{uuid.uuid4().hex[:8]}@example.com"
#
# def test_play_for_free_and_signup_happy_flow(browser):
#     browser.get("https://staging.goldmachine.com/")
#
#     # Step 1: Click "Play For Free"
#     play_for_free = PlayForFree(browser)
#     play_for_free.click_play_for_free()
#
#     # Step 2: Fill signup form
#     signup_page = SignupPage(browser)
#     # Wait until form is visible
#     WebDriverWait(browser, 10).until(
#         EC.visibility_of_element_located(signup_page.EMAIL_INPUT)
#     )
#
#     email = _unique_email()
#     password = "Test@1234"
#
#     signup_page.enter_email(email)
#     signup_page.enter_password(password)
#     signup_page.enter_confirm_password(password)
#     signup_page.accept_terms()
#     signup_page.confirm_age()
#     signup_page.click_submit()
#
#     # Step 3: Assert redirection to /casino
#     WebDriverWait(browser, 30).until(EC.url_contains("/casino"))
#     assert "/casino" in browser.current_url

import uuid
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from Pages.signup_page import SignupPage
from Pages.play_for_free import PlayForFree

def _unique_email():
    """Generate a unique email for each signup attempt"""
    return f"test_{uuid.uuid4().hex[:8]}@example.com"

@pytest.mark.smoke
def test_play_for_free_and_signup_happy_flow(browser):
    browser.get("https://staging.goldmachine.com/")

    # Step 1: Click "Play For Free" (scrolling handled inside the page object)
    play_page = PlayForFree(browser)
    play_page.click_play_for_free()

    # Step 2: Fill signup form
    signup_page = SignupPage(browser)
    email = _unique_email()
    password = "Test@1234"

    signup_page.enter_email(email)
    signup_page.enter_password(password)
    signup_page.enter_confirm_password(password)
    signup_page.accept_terms()
    signup_page.confirm_age()
    signup_page.click_submit()

    # Step 3: Assert redirection to /casino
    WebDriverWait(browser, 30).until(EC.url_contains("/casino"))
    assert "/casino" in browser.current_url
