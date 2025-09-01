import pytest
import time
from pages.base_page import BasePage
from pages.Info_page import InfoPage
from pages.LoginPage import HomePage

@pytest.mark.parametrize("username,password,fname,mname,lname,dob,option_text", [
    ("Admin", "admin123", "Sowmya", " ", "G", "1997-09-28", "Indian"),
    ("Admin", "admin123", "Yashwanth", "M", "R", "1995-05-15", "American")
])
def test_orangehrm_info_update(driver, username, password, fname, mname, lname, dob, option_text):
    home = HomePage(driver)
    home.login(username, password)
    time.sleep(5)

    info = InfoPage(driver)
    info.info_details(fname, mname, lname, dob)
    info.select_custom_dropdown(info.Nationality_Dropdown, option_text)
    time.sleep(5)

    # Simple assertion: check if My Info page loaded successfully
    assert "viewPersonalDetails" in driver.current_url
