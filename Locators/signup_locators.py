from selenium.webdriver.common.by import By

class SignupLocators:
    SIGNUP_BTN = (By.XPATH, "//button[@type='button' and text()='Signup']")
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    CONFIRM_INPUT = (By.NAME, "confirmPassword")
    TERMS_CHECKBOX = (By.NAME, "agree")
    AGE_CHECKBOX = (By.NAME, "age")
    SUBMIT_BTN = (By.XPATH, "//button[normalize-space()='Submit']")
