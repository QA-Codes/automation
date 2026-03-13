from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class FacebookLink:
    def __init__(self, driver, timeout=25):
        self.driver = driver
        self.timeout = timeout
        # Stable locator for Facebook
        self.FACEBOOK_LINK = (By.XPATH, "//a[contains(@href, 'facebook.com/goldmachine')]")

    def click_and_switch(self):
        """
        Click the Facebook link and switch to the new tab.
        """
        try:
            # Wait for element and scroll into view
            link_element = WebDriverWait(self.driver, self.timeout).until(
                EC.presence_of_element_located(self.FACEBOOK_LINK)
            )
            self.driver.execute_script("""
                arguments[0].scrollIntoView({block: 'center'});
                window.scrollBy(0, -100);
            """, link_element)

            # Click using JavaScript
            self.driver.execute_script("arguments[0].click();", link_element)
            print("✅ Facebook link clicked!")

            # Switch to new tab
            windows = self.driver.window_handles
            self.driver.switch_to.window(windows[-1])
            print(f"✅ Switched to Facebook tab: {self.driver.title}")

        except Exception as e:
            raise Exception(f"❌ Failed to click Facebook link or switch: {e}")
