from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

        # Locators
        self.login_button = (By.XPATH, "//button[@type='button' and text()='Login']")
        self.email_field = (By.XPATH, "(//input[contains(@placeholder,'Enter your email')])")
        self.password_field = (By.XPATH, "//input[@placeholder='********']")
        # self.confirm_password_field = (By.XPATH, "(//input[@name='confirmPassword'])[1]")
        # self.terms_condition_checkbox = (By.XPATH, "(//input[@name='agree'])[1]")
        # self.age_confirmation_checkbox = (By.XPATH, "(//input[@name='age'])[1]")
        self.submit_button = (By.XPATH, "//button[@type='submit' and text()='Submit']")

    def click_login(self):
        self.wait.until(EC.element_to_be_clickable(self.login_button)).click()

    def enter_email(self, email):
        self.wait.until(EC.element_to_be_clickable(self.email_field)).send_keys(email)

    def enter_password(self, password):
        self.wait.until(EC.element_to_be_clickable(self.password_field)).send_keys(password)

    def wait_for_dashboard(self):
        WebDriverWait(self.driver, 10).until(
            EC.url_contains("/casino")
            )

    # def enter_confirm_password(self, confirm_password):
    #     self.wait.until(EC.element_to_be_clickable(self.confirm_password_field)).send_keys(confirm_password)
    #
    # def accept_terms(self):
    #     self.wait.until(EC.element_to_be_clickable(self.terms_condition_checkbox)).click()
    #
    # def confirm_age(self):
    #     self.wait.until(EC.element_to_be_clickable(self.age_confirmation_checkbox)).click()

    def click_submit(self):
        self.wait.until(EC.element_to_be_clickable(self.submit_button)).click()
