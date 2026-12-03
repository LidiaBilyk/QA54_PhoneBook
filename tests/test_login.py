import logging

import allure

from pages.login_page import LoginPage

logger = logging.getLogger()

VALID_EMAIL = "test1@gg.com"
INVALID_EMAIL = "test1gg.com"
UNREGISTERED_EMAIL = "tes@gg.com"
VALID_PASSWORD = "Aa_1234!"
INVALID_PASSWORD = "Aa1234"

@allure.title("LOGIN TEST")
@allure.description("User with valid data login SUCCESS")
@allure.feature("Login with valid data")
@allure.story("Login story")
def test_valid_login_success(driver):
    login_page = LoginPage(driver)
    logger.info("Testing successful registration")
    login_page.open_login_page()
    login_page.fill_email_field(VALID_EMAIL)
    login_page.fill_password_field(VALID_PASSWORD)
    login_page.click_login_button()
    assert login_page.is_sign_out_displayed()

def test_with_wrong_email(driver):
    login_page = LoginPage(driver)
    logger.info("Testing wrong email registration")
    login_page.open_login_page()
    login_page.fill_email_field(INVALID_EMAIL)
    login_page.fill_password_field(VALID_PASSWORD)
    login_page.click_login_button()
    assert login_page.get_alert_text() == "Wrong email or password"
    login_page.accept_alert()

def test_with_valid_email_and_invalid_password(driver):
    login_page = LoginPage(driver)
    logger.info("Testing invalid email registration")
    login_page.open_login_page()
    login_page.fill_email_field(VALID_EMAIL)
    login_page.fill_password_field(INVALID_PASSWORD)
    login_page.click_login_button()
    assert login_page.get_alert_text() == "Wrong email or password"
    login_page.accept_alert()

def test_login_unregistered_user(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.fill_email_field(UNREGISTERED_EMAIL)
    login_page.fill_password_field(VALID_PASSWORD)
    login_page.click_login_button()
    assert login_page.get_alert_text() == "Wrong email or password"
    login_page.accept_alert()

