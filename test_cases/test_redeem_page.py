import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from Pages.redeem_page import Redeem  # adjust import path to your structure
from conftest import browser


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    service = Service()  # will auto-pick chromedriver from PATH if available
    driver = webdriver.Chrome(service=service, options=options)
    yield driver
    driver.quit()


def test_redeem_flow(driver):
    redeem = Redeem(driver)

    # -------------------- Step 1: Open site --------------------
    driver.get("https://staging.goldmachine.com")   # replace with your URL

    # -------------------- Step 2: Login --------------------
    redeem.click_login()
    redeem.enter_email("rakesh.ahuja@grepruby.io")   # replace with valid test email
    redeem.enter_password("Test@1234")           # replace with valid test password
    redeem.click_submit()
    redeem.wait_for_dashboard()

    # -------------------- Step 3: Close bonus popup if exists --------------------
    redeem.click_cross_button()

    # -------------------- Step 4: Redeem Flow --------------------
    # Click first Redeem button
    redeem.click_redeem_button(second=False)

    # Click second Redeem button (inside popup/modal)
    redeem.click_redeem_button(second=True)

    # Select card option
    redeem.select_card_option()

    # Next step
    redeem.click_next()

    # Enter redeem amount
    redeem.enter_redeem_amount("10")

    # Final redeem
    redeem.click_final_redeem()

    # -------------------- Step 5: Validate Toast --------------------
    redeem.wait_for_toast_message("Redeem Request created successfully")

