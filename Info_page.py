from selenium.webdriver.common.by import By
from .base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC



class InfoPage(BasePage):

    my_info = (By.XPATH,"//span[text()='My Info']")
    First_Name = (By.NAME,"firstName")
    Middle_Name = (By.NAME,"middleName")
    Last_Name = (By.NAME,"lastName")
    DOB_Field = (By.XPATH,"(//input[@placeholder='yyyy-dd-mm'])[2]")
    Gender = (By.XPATH,"//label[text()='Female']")
    Nationality_Dropdown = (By.XPATH, "(//div[@class='oxd-select-wrapper'])[1]")
    Dropdown_Options = (By.XPATH, "//div[@role='listbox']//div[@role='option']")
    Save_Info_Page = (By.XPATH,"(//button[@type='submit'])[1]")
    # drop_month = (By.XPATH,"//li[@class='oxd-calendar-selector-month']")
    # drop_year = (By.XPATH,"//li[@class='oxd-calendar-selector-year']")

    def info_details(self,fname,mname,lname,dob):
        self.click_func(self.my_info)
        # self.click_func(self.First_Name)
        self.set_text(self.First_Name,fname)
        # self.click_func(self.Last_Name)
        self.set_text(self.Last_Name,lname)
        # self.click_func(self.Middle_Name)
        self.set_text(self.Middle_Name,mname)
        self.set_text(self.DOB_Field,dob)
        self.click_func(self.Gender)


    def select_custom_dropdown(self, dropdown_locator, option_text):
        # Click dropdown to open
        self.click_func(dropdown_locator)

        # Wait and get all options
        options = self.wait.until(EC.presence_of_all_elements_located(self.Dropdown_Options))

        # Loop until match
        for option in options:
            if option.text.strip().lower() == option_text.strip().lower():
                option.click()
                break

        self.click_func(self.Save_Info_Page)