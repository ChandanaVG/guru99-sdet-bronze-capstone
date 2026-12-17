from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    USER_ID = (By.NAME, "uid")
    PASSWORD = (By.NAME, "password")
    LOGIN_BUTTON = (By.NAME, "btnLogin")
    RESET_BUTTON = (By.NAME, "btnReset")

    def __init__(self, driver, url):
        self.driver = driver
        self.url = url

    def open(self):
        self.driver.get(self.url)

    def get_title(self):
        return self.driver.title

    def is_login_form_displayed(self):
        return all(
            self.driver.find_element(*locator).is_displayed()
            for locator in (self.USER_ID, self.PASSWORD, self.LOGIN_BUTTON, self.RESET_BUTTON)
        )

    def login(self, user_id, password):
        wait = WebDriverWait(self.driver, 15)
        wait.until(EC.visibility_of_element_located(self.USER_ID)).clear()
        self.driver.find_element(*self.USER_ID).send_keys(user_id)
        self.driver.find_element(*self.PASSWORD).clear()
        self.driver.find_element(*self.PASSWORD).send_keys(password)
        wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()
