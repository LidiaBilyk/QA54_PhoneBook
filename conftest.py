import pytest
from selenium import webdriver
import logging

from pages.add_contact_page import ContactPage
from pages.contacts_page import ContactsPage
from pages.login_page import LoginPage
from tests.test_edit_contact import create_contact
from tests.test_login import VALID_EMAIL, VALID_PASSWORD
from utils.logger_config import configure_logger

configure_logger()
logger = logging.getLogger(__name__)

@pytest.fixture
def driver():
    logger.info("Starting browser")
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.maximize_window()
    driver.get("https://telranedu.pages.dev/")
    yield driver
    logger.info("Ending browser")
    driver.quit()


@pytest.fixture
def authentification(driver):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.fill_email_field(VALID_EMAIL)
    login_page.fill_password_field(VALID_PASSWORD)
    login_page.click_login_button()

    return driver

@pytest.fixture
def ensure_min_contacts(authentification):
    contacts_page = ContactsPage(authentification)
    contact_page = ContactPage(authentification)

    contacts_page.open_contact_list()
    count = contacts_page.get_contact_cards_number()
    if count < 1:
        logger.warning(f"Contact list has {count} contacts(<1), creating new contact")
    while contacts_page.get_contact_cards_number() < 1:
        contact_page.create_contact_steps(create_contact())
        contacts_page.open_contact_list()
    return authentification

