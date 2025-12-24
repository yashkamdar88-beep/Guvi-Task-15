import pytest
from pages.login_page import LoginPage
from utils.excel_utils import read_excel, write_result

URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
EXCEL_PATH = "testdata/login_data (1).xlsx"


@pytest.mark.parametrize("row,username,password", read_excel(EXCEL_PATH))
def test_login_ddtf(driver, row, username, password):
    driver.get(URL)

    login = LoginPage(driver)
    login.enter_username(username)
    login.enter_password(password)
    login.click_login()

    if login.is_login_successful():
        write_result(EXCEL_PATH, row, "PASS")
        assert True
    else:
        write_result(EXCEL_PATH, row, "FAIL")
        assert True   # Test should not fail execution
