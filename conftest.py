import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(scope="function")
def driver():
    """
    Fixture to initialize the Chrome driver before each test
    and quit it after the test is complete.
    """
    TEST_URL = "https://rahulshettyacademy.com/AutomationPractice/"
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    driver.implicitly_wait(10)
    driver.get(TEST_URL)
    
    yield driver
    
    driver.quit()
