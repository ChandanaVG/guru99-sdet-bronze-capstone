from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ManagerHomePage:
    MANAGER_LINK = (By.LINK_TEXT, "Manager")
    NEW_CUSTOMER_LINK = (By.LINK_TEXT, "New Customer")

    def __init__(self, driver):
        self.driver = driver

    def get_title(self):
        return self.driver.title

    def is_manager_home_displayed(self):
        return WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(self.MANAGER_LINK)
        ).is_displayed()

    def are_required_links_displayed(self):
        wait = WebDriverWait(self.driver, 15)
        manager = wait.until(EC.visibility_of_element_located(self.MANAGER_LINK))
        new_customer = wait.until(EC.visibility_of_element_located(self.NEW_CUSTOMER_LINK))
        return manager.is_displayed() and new_customer.is_displayed()
