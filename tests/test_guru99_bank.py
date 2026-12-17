import pytest

from pages.login_page import LoginPage
from pages.manager_home_page import ManagerHomePage
from utils.config import get_config
from utils.excel_reader import ExcelReader


@pytest.fixture
def login_page(driver):
    page = LoginPage(driver, get_config("APP_URL"))
    page.open()
    return page


def perform_login(driver, login_page):
    user_id, password = ExcelReader.get_login_credentials()
    login_page.login(user_id, password)
    return ManagerHomePage(driver)


def test_tc1_login_page_title(driver, login_page):
    assert login_page.get_title() == get_config("LOGIN_PAGE_TITLE")


def test_tc2_login_page_ui_elements(login_page):
    assert login_page.is_login_form_displayed(), (
        "Expected UserID, Password, LOGIN and RESET elements to be visible"
    )



def test_tc3_successful_login(driver, login_page):
    manager_page = perform_login(driver, login_page)

    # Validate that the Manager Home Page is displayed
    assert manager_page.is_manager_home_displayed(), \
        "Manager home screen did not load"

    # Validate successful navigation to the Manager page
    assert "managerhomepage.php" in driver.current_url.lower(), \
        "Browser did not navigate to manager page"



def test_tc4_manager_page_title(driver, login_page):
    manager_page = perform_login(driver, login_page)
    assert manager_page.is_manager_home_displayed()
    assert manager_page.get_title() == get_config("MANAGER_PAGE_TITLE")


def test_tc5_manager_home_ui_elements(driver, login_page):
    manager_page = perform_login(driver, login_page)
    assert manager_page.are_required_links_displayed(), (
        "Manager and New Customer links should both be visible"
    )
