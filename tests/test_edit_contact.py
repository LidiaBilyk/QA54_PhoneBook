import allure
import pytest
import logging
from faker import Faker

from models.contact import Contact
from pages.add_contact_page import ContactPage
from pages.contacts_page import ContactsPage

fake = Faker()
logger = logging.getLogger(__name__)
def create_contact():
    return Contact(
        fake.first_name(),
        fake.last_name(),
        fake.numerify("05#########"),
        fake.email(),
        fake.street_address(),
        fake.sentence(nb_words=2))


@allure.title("TEST edit contact name")
@allure.description("User with valid contact name")
def test_edit_contact_name_field(authentification):
    contact_page = ContactPage(authentification)
    contacts_page = ContactsPage(authentification)

    contact = create_contact()

    contact_page.create_contact_steps(contact)

    new_name = fake.first_name()

    contacts_page.open_contact_details_card(contact.phone)
    contacts_page.open_edit_contact_mode()
    contacts_page.set_edit_mode(contacts_page.FIRST_NAME_INPUT, new_name)
    contacts_page.submit_edit()

    assert contacts_page.contact_name_updated() == new_name

def test_edit_contact_last_name_field(authentification):
    contact_page = ContactPage(authentification)
    contacts_page = ContactsPage(authentification)

    contact = create_contact()

    contact_page.create_contact_steps(contact)

    new_name = fake.last_name()

    contacts_page.open_contact_details_card(contact.phone)
    contacts_page.open_edit_contact_mode()
    contacts_page.set_edit_mode(contacts_page.LAST_NAME_INPUT, new_name)
    contacts_page.submit_edit()

    assert contacts_page.contact_last_name_updated() == new_name

def test_edit_contact_phone_field(authentification):
    logger.info("test_edit_contact_phone_field starts")
    contact_page = ContactPage(authentification)
    contacts_page = ContactsPage(authentification)

    contact = create_contact()

    contact_page.create_contact_steps(contact)

    new_phone = fake.numerify("05#########")
    logger.debug(f"Old phone number is {contact.phone}")
    logger.debug(f"New phone number is {new_phone}")


    contacts_page.open_contact_details_card(contact.phone)
    contacts_page.open_edit_contact_mode()
    contacts_page.set_edit_mode(contacts_page.PHONE_INPUT, new_phone)
    contacts_page.submit_edit()

    assert contacts_page.contact_cards_visible(new_phone)

def test_edit_contact_email_field(authentification):
    contact_page = ContactPage(authentification)
    contacts_page = ContactsPage(authentification)

    contact = create_contact()

    contact_page.create_contact_steps(contact)

    new_email = fake.email()

    contacts_page.open_contact_details_card(contact.phone)
    contacts_page.open_edit_contact_mode()
    contacts_page.set_edit_mode(contacts_page.EMAIL_INPUT, new_email)
    contacts_page.submit_edit()

    assert contacts_page.contact_email_updated() == new_email

def test_edit_contact_address_field(authentification):
    contact_page = ContactPage(authentification)
    contacts_page = ContactsPage(authentification)

    contact = create_contact()

    contact_page.create_contact_steps(contact)

    new_address = fake.street_address()

    contacts_page.open_contact_details_card(contact.phone)
    contacts_page.open_edit_contact_mode()
    contacts_page.set_edit_mode(contacts_page.ADDRESS_INPUT, new_address)
    contacts_page.submit_edit()

    assert contacts_page.contact_address_updated() == new_address

@pytest.mark.xfail(
    strict=True,
    raises=AssertionError,
    reason="Bug: Phone number is mandatory, but alert is not visible"
)
def test_edit_contact_empty_phone_negative(authentification):
    contact_page = ContactPage(authentification)
    contacts_page = ContactsPage(authentification)

    contact = create_contact()

    contact_page.create_contact_steps(contact)

    new_phone = ""

    contacts_page.open_contact_details_card(contact.phone)
    contacts_page.open_edit_contact_mode()
    contacts_page.set_edit_mode(contacts_page.PHONE_INPUT, new_phone)
    contacts_page.submit_edit()
    assert contact_page.is_alert_visible()
    assert "Phone number must contain only digits" in contact_page.get_alert_text()
    contact_page.accept_alert()

@pytest.mark.xfail(
    strict=True,
    raises=AssertionError,
    reason="Bug: Phone number is not valid, but alert is not visible"
)
def test_edit_contact_invalid_phone_negative(authentification):
    contact_page = ContactPage(authentification)
    contacts_page = ContactsPage(authentification)

    contact = create_contact()

    contact_page.create_contact_steps(contact)

    new_phone = "qwertyuiop"

    contacts_page.open_contact_details_card(contact.phone)
    contacts_page.open_edit_contact_mode()
    contacts_page.set_edit_mode(contacts_page.PHONE_INPUT, new_phone)
    contacts_page.submit_edit()
    assert contact_page.is_alert_visible()
    assert "Phone number must contain only digits" in contact_page.get_alert_text()
    contact_page.accept_alert()