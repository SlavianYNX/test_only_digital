from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class BasePage:
    
    def __init__(self, driver):
        self.driver = driver
        
    def get_current_url(self):
        return self.driver.current_url
    
    def click_button(self, locator):
        self.driver.find_element(*locator).click()
        
    def wait_element_to_be_clickable(self,locator):
        WebDriverWait(self.driver, 700).until(EC.element_to_be_clickable(locator))

    def wait_element_load(self, locator):
        WebDriverWait(self.driver, 700).until(EC.visibility_of_element_located(locator))
        
    def wait_element_to_be_url(self, locator):
        WebDriverWait(self.driver, 30).until(EC.url_to_be(self.driver.current_url))
        
    def check_element(self, locator):
        self.wait_element_load(locator)
        return self.driver.find_element(*locator).is_displayed()
    
    def check_element_text(self, locator):
        return self.driver.find_element(*locator).text
    
    def scroll_to_element(self, locator):
        self.driver.execute_script("arguments[0].scrollIntoView();", self.driver.find_element(*locator))
        
    def time_sleep(self, second):
        time.sleep(second)