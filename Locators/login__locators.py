from selenium.webdriver.common.by import By

class LoginLocators:
    LOGIN_BUTTON = (By.XPATH, "//button[@type='button' and text()='Login']")
    EMAIL_FIELD = (By.XPATH, "(//input[contains(@placeholder,'Enter your email')])")
    PASSWORD_FIELD = (By.XPATH, "//input[@placeholder='********']")
    # If needed later, uncomment:
    # CONFIRM_PASSWORD_FIELD = (By.XPATH, "(//input[@name='confirmPassword'])[1]")
    # TERMS_CONDITION_CHECKBOX = (By.XPATH, "(//input[@name='agree'])[1]")
    # AGE_CONFIRMATION_CHECKBOX = (By.XPATH, "(//input[@name='age'])[1]")
    SUBMIT_BUTTON = (By.XPATH, "//button[@type='submit' and text()='Submit']")
