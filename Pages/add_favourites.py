from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class HomePage:
    def __init__(self, driver, timeout=25):
        self.driver = driver
        self.timeout = timeout

    # Locator for Home button/icon
    HOME_SVG = (By.XPATH, "//div[span[text()='Home']]//svg")

    # Locator for heart icon inside any game card
    HEART_ICON = (By.XPATH,
        "//div[contains(@class,'game-card')]//svg[@width='20' and @height='20']/g/path[@fill='white']"
    )

    # --- Action: Click the Home icon (vertical scroll) ---
    def click_home(self):
        try:
            home = WebDriverWait(self.driver, self.timeout).until(
                EC.presence_of_element_located(self.HOME_SVG)
            )
            # Scroll vertically into view
            self.driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center', behavior: 'smooth'});", home
            )
            WebDriverWait(self.driver, self.timeout).until(
                EC.element_to_be_clickable(self.HOME_SVG)
            )
            home.click()
            print("✅ Home icon clicked successfully!")
        except Exception as e:
            raise Exception(f"❌ Failed to click Home icon: {e}")

    # --- Action: Click the heart icon (horizontal scroll if needed) ---
    def click_heart_icon(self):
        try:
            heart = WebDriverWait(self.driver, self.timeout).until(
                EC.presence_of_element_located(self.HEART_ICON)
            )
            # Scroll horizontally (move game card into view)
            self.driver.execute_script(
                "arguments[0].scrollIntoView({inline: 'center', block: 'nearest'});", heart
            )
            WebDriverWait(self.driver, self.timeout).until(
                EC.element_to_be_clickable(self.HEART_ICON)
            )
            heart.click()
            print("✅ Heart icon clicked successfully!")
        except Exception as e:
            raise Exception(f"❌ Failed to click heart icon: {e}")
