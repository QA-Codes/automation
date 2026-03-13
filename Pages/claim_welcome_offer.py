from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ClaimWelcomeOffer:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    # Locators
    CLAIM_WELCOME_OFFER = (By.XPATH, "//button[normalize-space()='Claim welcome offer']")
    # SIGNUP_BTN = (By.XPATH, "//button[@type='button' and text()='Signup']")   # adjust selector
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    CONFIRM_INPUT = (By.NAME, "confirmPassword")
    TERMS_CHECKBOX = (By.NAME, "agree")
    AGE_CHECKBOX = (By.NAME, "age")
    SUBMIT_BTN = (By.XPATH, "//button[normalize-space()='Submit']")

    # Actions
    def click_claim_welcome_offer(self):
        self.wait.until(EC.element_to_be_clickable(self.CLAIM_WELCOME_OFFER)).click()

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
