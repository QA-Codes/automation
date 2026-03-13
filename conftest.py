import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture
def browser():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    yield driver
    driver.quit()

# @pytest.hookimpl(tryfirst=True, hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#     outcome = yield
#     report = outcome.get_result()
#
#     if report.when == "call" and report.failed:
#         driver = item.funcargs.get("browser")
#         if driver:
#             # Create reports/screenshots folder if not exists
#             screenshots_dir = os.path.join("reports", "screenshots")
#             os.makedirs(screenshots_dir, exist_ok=True)
#
#             # Build screenshot filename
#             timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
#             filename = os.path.join(screenshots_dir, f"{item.name}_{timestamp}.png")
#
#             # Save screenshot
#             driver.save_screenshot(filename)
#             print(f"\n📸 Screenshot saved at: {filename}")
