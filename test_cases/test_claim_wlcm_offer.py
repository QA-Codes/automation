import uuid
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Pages.claim_welcome_offer import ClaimWelcomeOffer
from Pages.signup_page import SignupPage

def _unique_email():
    """Generate a unique email for each signup attempt"""
    return f"test_{uuid.uuid4().hex[:8]}@example.com"

def test_claim_welcome_offer_and_signup_happy_flow(browser):
    browser.get("https://staging.goldmachine.com/")

    # Step 1: Click "Claim welcome offer"
    claim_page = ClaimWelcomeOffer(browser)
    claim_page.click_claim_welcome_offer()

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
