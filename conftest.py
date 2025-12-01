from selenium import webdriver
import pytest



@pytest.fixture(scope="function")
def driver():
    chrome_options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    driver.set_page_load_timeout(5)
    driver.get("https://only.digital/")
    yield driver
    driver.quit()