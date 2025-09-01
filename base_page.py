from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from time import sleep



class BasePage:
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,30)

    def click_func(self,locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def set_text(self,locator,text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.click()
        element.send_keys(Keys.CONTROL , "a")
        element.send_keys(Keys.DELETE)
        element.clear()
        sleep(3)
        element.send_keys(text)