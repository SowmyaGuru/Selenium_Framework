from selenium.webdriver.common.by import By
from .base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC


class HomePage(BasePage):
    __username = (By.XPATH,"//input[@placeholder='Username']")
    __password = (By.XPATH,"//input[@placeholder='Password']")
    __login_Button = (By.XPATH,"//button[@type='submit']")

    def login(self,username,pwd):
         self.set_text(self.__username,username)
         self.set_text(self.__password,pwd)
         self.click_func(self.__login_Button)









