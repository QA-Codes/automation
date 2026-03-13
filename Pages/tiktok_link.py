from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TiktokLink:
    def __init__(self, driver, timeout=25):
        self.driver = driver
        self.timeout = timeout
        # Stable locator for Tiktok
        self.TIKTOK_LINK = (By.XPATH, "//a[@href='https://www.tiktok.com/@goldmachinecasino']")

    def click_and_switch(self):
        """
        Click the Tiktok link and switch to the new tab.
        """
        try:
            # Wait for element and scroll into view
            link_element = WebDriverWait(self.driver, self.timeout).until(
                EC.presence_of_element_located(self.TIKTOK_LINK)
            )
            self.driver.execute_script("""
                arguments[0].scrollIntoView({block: 'center'});
                window.scrollBy(0, -100);
            """, link_element)

            # Click using JavaScript
            self.driver.execute_script("arguments[0].click();", link_element)
            print("✅ Tiktok link clicked!")

            # Switch to new tab
            windows = self.driver.window_handles
            self.driver.switch_to.window(windows[-1])
            print(f"✅ Switched to Tiktok tab: {self.driver.title}")

        except Exception as e:
            raise Exception(f"❌ Failed to click Tiktok link or switch: {e}")
