import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Redeem:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

        # -------------------- Locators --------------------
        self.login_button = (By.XPATH, "//button[@type='button' and normalize-space()='Login']")
        self.email_field = (By.XPATH, "//input[contains(@placeholder,'Enter your email')]")
        self.password_field = (By.XPATH, "//input[@placeholder='********']")
        self.submit_button = (By.XPATH, "//button[@type='submit' and normalize-space()='Submit']")
        self.cross_button = (By.XPATH, "//button[contains(text(),'Claim your bonus Now!')]")

        # ✅ Fixed Redeem buttons
        self.redeem_button = (By.XPATH, "//button[normalize-space()='Redeem']")
        self.second_redeem_button = (By.CSS_SELECTOR, "div[data-headlessui-state='open'] button[type='button']")

        self.select_card_circle = (By.XPATH, "(//div[contains(@class,'rounded-full')])[2]")
        self.next_button = (By.XPATH, "//button[normalize-space()='Next']")
        self.enter_amount = (By.NAME, "amount")
        self.final_redeem_button = (By.XPATH, "//button[@type='submit' and normalize-space()='Redeem']")
        self.toast_message = "//div[contains(@class,'Toastify')]//div[contains(text(),'{msg}')]"

    # -------------------- Login Methods --------------------
    def click_login(self):
        self.wait.until(EC.element_to_be_clickable(self.login_button)).click()

    def enter_email(self, email):
        self.wait.until(EC.element_to_be_clickable(self.email_field)).send_keys(email)

    def enter_password(self, password):
        self.wait.until(EC.element_to_be_clickable(self.password_field)).send_keys(password)

    def click_submit(self):
        self.wait.until(EC.element_to_be_clickable(self.submit_button)).click()

    def click_cross_button(self):
        try:
            self.wait.until(EC.element_to_be_clickable(self.cross_button)).click()
        except:
            pass  # Ignore if the button doesn't appear

    def wait_for_dashboard(self):
        self.wait.until(EC.url_contains("/casino"))
        assert "/casino" in self.driver.current_url, "Login failed: Dashboard not reached"

    # -------------------- Redeem Flow Methods --------------------
    def click_redeem_button(self, second=False):
        """Click first or second redeem button"""
        button = self.second_redeem_button if second else self.redeem_button
        self.wait.until(EC.element_to_be_clickable(button)).click()

    def select_card_option(self):
        """Select the card for redeeming"""
        # Wait for all cards container
        self.wait.until(
            EC.visibility_of_all_elements_located(
                (By.XPATH, "//div[contains(@class,'rounded-full') and contains(@class,'border-golden-100')]")
            )
        )
        # Click the second circle/card (or first if needed)
        cards = self.driver.find_elements(
            By.XPATH, "//div[contains(@class,'rounded-full') and contains(@class,'border-golden-100')]"
        )
        if len(cards) >= 2:
            self.driver.execute_script("arguments[0].scrollIntoView(true);", cards[1])
            self.wait.until(EC.element_to_be_clickable(cards[1])).click()
        elif cards:
            self.driver.execute_script("arguments[0].scrollIntoView(true);", cards[0])
            self.wait.until(EC.element_to_be_clickable(cards[0])).click()
        else:
            raise Exception("No cards found to select")

    def click_next(self):
        self.wait.until(EC.element_to_be_clickable(self.next_button)).click()

    def enter_redeem_amount(self, amount):
        self.wait.until(EC.element_to_be_clickable(self.enter_amount)).send_keys(amount)

    def click_final_redeem(self):
        self.wait.until(EC.element_to_be_clickable(self.final_redeem_button)).click()

    # -------------------- Toast Methods --------------------
    def wait_for_toast_message(self, msg, timeout=30):
        """Wait for toast message and assert it is visible"""
        toast_locator = (By.XPATH, self.toast_message.format(msg=msg))
        element = WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(toast_locator),
            message=f"Toast message '{msg}' not displayed within {timeout} seconds"
        )
        assert element.is_displayed(), f"Toast message '{msg}' is not visible"
        return True
