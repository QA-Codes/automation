import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Pages.facebook_link import FacebookLink  # Adjust import path
from Pages.youtube__link import YoutubeLink


@pytest.fixture(scope="module")
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

def test_youtube_link(driver):
    # Open the main site
    driver.get("https://staging.goldmachine.com")  # replace with your URL

    # Initialize POM for Youtube
    youtube = YoutubeLink(driver)

    # Click Facebook and switch
    youtube.click_and_switch()

    # Assertion: URL contains facebook domain
    current_url = driver.current_url
    assert "youtube.com/@goldmachinecasino" in current_url, f"❌ Youtube URL mismatch: {current_url}"

    # Optional: wait for body to load
    WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.TAG_NAME, "body")))

    # Close Facebook tab and switch back
    driver.close()
    driver.switch_to.window(driver.window_handles[0])
    print("✅ Youtube test completed successfully")
