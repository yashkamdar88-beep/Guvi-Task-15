from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    username = (By.NAME, "username")
    password = (By.NAME, "password")
    login_btn = (By.XPATH, "//button[@type='submit']")
    dashboard = (By.XPATH, "//h6[text()='Dashboard']")

    def enter_username(self, uname):
        self.wait.until(EC.visibility_of_element_located(self.username)).clear()
        self.driver.find_element(*self.username).send_keys(uname)

    def enter_password(self, pwd):
        self.driver.find_element(*self.password).clear()
        self.driver.find_element(*self.password).send_keys(pwd)

    def click_login(self):
        self.wait.until(EC.element_to_be_clickable(self.login_btn)).click()

    def is_login_successful(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.dashboard))
            return True
        except:
            return False
