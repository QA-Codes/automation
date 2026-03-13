# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# class PlayForFree:
#     def __init__(self, driver):
#         self.driver = driver
#         self.wait = WebDriverWait(driver, 20)
#
#     # Locators
#     PLAY_FOR_FREE_BTN = (By.XPATH, "//button[normalize-space()='Play For Free']")
#     EMAIL_INPUT = (By.NAME, "email")
#     PASSWORD_INPUT = (By.NAME, "password")
#     CONFIRM_INPUT = (By.NAME, "confirmPassword")
#     TERMS_CHECKBOX = (By.NAME, "agree")
#     AGE_CHECKBOX = (By.NAME, "age")
#     SUBMIT_BTN = (By.XPATH, "//button[normalize-space()='Submit']")
#
#     # Actions
#     def click_play_for_free(self):
#         # Wait for presence first
#         button = self.wait.until(EC.presence_of_element_located(self.PLAY_FOR_FREE_BTN))
#         # Scroll into view
#         self.driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", button)
#         # Click when clickable
#         self.wait.until(EC.element_to_be_clickable(self.PLAY_FOR_FREE_BTN)).click()
#
#     def enter_email(self, email):
#         field = self.wait.until(EC.visibility_of_element_located(self.EMAIL_INPUT))
#         field.clear()
#         field.send_keys(email)
#
#     def enter_password(self, password):
#         field = self.wait.until(EC.visibility_of_element_located(self.PASSWORD_INPUT))
#         field.clear()
#         field.send_keys(password)
#
#     def enter_confirm_password(self, password):
#         field = self.wait.until(EC.visibility_of_element_located(self.CONFIRM_INPUT))
#         field.clear()
#         field.send_keys(password)
#
#     def accept_terms(self):
#         checkbox = self.wait.until(EC.element_to_be_clickable(self.TERMS_CHECKBOX))
#         if not checkbox.is_selected():
#             checkbox.click()
#
#     def confirm_age(self):
#         checkbox = self.wait.until(EC.element_to_be_clickable(self.AGE_CHECKBOX))
#         if not checkbox.is_selected():
#             checkbox.click()
#
#     def click_submit(self):
#         self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BTN)).click()

import uuid
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from Pages.signup_page import SignupPage

class PlayForFree:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

        # Locators
        self.PLAY_FOR_FREE_BTN = (By.XPATH, "//button[normalize-space()='Play For Free']")
        self.EMAIL_INPUT = (By.NAME, "email")
        self.PASSWORD_INPUT = (By.NAME, "password")
        self.CONFIRM_INPUT = (By.NAME, "confirmPassword")
        self.TERMS_CHECKBOX = (By.NAME, "agree")
        self.AGE_CHECKBOX = (By.NAME, "age")
        self.SUBMIT_BTN = (By.XPATH, "//button[normalize-space()='Submit']")

    def click_play_for_free(self):
        # Scroll into view first
        element = self.wait.until(EC.presence_of_element_located(self.PLAY_FOR_FREE_BTN))
        ActionChains(self.driver).move_to_element(element).perform()
        self.wait.until(EC.element_to_be_clickable(self.PLAY_FOR_FREE_BTN)).click()

    # Signup actions (optional reuse if needed)
    def enter_email(self, email):
        field = self.wait.until(EC.visibility_of_element_located(self.EMAIL_INPUT))
        field.clear()
        field.send_keys(email)

    def enter_password(self, password):
        field = self.wait.until(EC.visibility_of_element_located(self.PASSWORD_INPUT))
        field.clear()
        field.send_keys(password)

    def enter_confirm_password(self, password):
        field = self.wait.until(EC.visibility_of_element_located(self.CONFIRM_INPUT))
        field.clear()
        field.send_keys(password)

    def accept_terms(self):
        checkbox = self.wait.until(EC.element_to_be_clickable(self.TERMS_CHECKBOX))
        if not checkbox.is_selected():
            checkbox.click()

    def confirm_age(self):
        checkbox = self.wait.until(EC.element_to_be_clickable(self.AGE_CHECKBOX))
        if not checkbox.is_selected():
            checkbox.click()

    def click_submit(self):
        self.wait.until(EC.element_to_be_clickable(self.SUBMIT_BTN)).click()


def _unique_email():
    """Generate a unique email for each signup attempt"""
    return f"test_{uuid.uuid4().hex[:8]}@example.com"


@pytest.mark.smoke
def test_play_for_free_and_signup_happy_flow(browser):
    browser.get("https://staging.goldmachine.com/")

    # Step 1: Click "Play For Free" (scrolling handled inside)
    play_page = PlayForFree(browser)
    play_page.click_play_for_free()

    # Step 2: Fill signup form using SignupPage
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
