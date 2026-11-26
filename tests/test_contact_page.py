import logging
import random

import pytest
from faker import Faker

from conftest import authentification
from data.contact_dataset import INVALID_CONTACT_FIELDS
from models.contact import Contact
from pages.add_contact_page import ContactPage
from pages.contacts_page import ContactsPage

fake = Faker()
logger = logging.getLogger(__name__)

@pytest.mark.parametrize(
    "phone",
    [
        fake.numerify("05#########"),
        fake.numerify("05##########")
    ]
)


def test_add_contact_success(authentification, phone):
    logger.info("test_add_contact_success starts")
    contact_page = ContactPage(authentification)
    random_suffix = random.randint(10000, 99999)
    contact = Contact(
        "User_first_name",
        "User_last_name",
        # f"09876543{random_suffix}",
        phone,
        f"user{random_suffix}@rtu.com",
        "User_address",
        fake.sentence(nb_words=4)
    )
    contact_page.create_contact_steps(contact)
    assert contact_page.contact_card_visible(contact.phone)

def test_add_contact_all_req_fields_success(authentification, phone):
    contact_page = ContactPage(authentification)
    contact = Contact(
        fake.first_name(),
        fake.last_name(),
        fake.numerify("05#########"),
        fake.email(),
        fake.street_address(),
        fake.sentence(nb_words=2)
    )
    contact_page.create_contact_steps(contact)
    assert contact_page.contact_card_visible(contact.phone)

@pytest.mark.xfail(
    strict=True,
    raises=AssertionError,
    reason="Bug: First name is mandatory, but alert is not visible"
)
def test_add_contact_empty_name_negative(authentification):
    contact_page = ContactPage(authentification)
    contact = Contact(
        "",
        fake.last_name(),
        fake.numerify("05#########"),
        fake.email(),
        fake.street_address(),
        fake.sentence(nb_words=2)
    )
    contact_page.create_contact_steps(contact)
    assert contact_page.is_alert_visible()
    assert "не должно быть пустым" in contact_page.get_alert_text()
    contact_page.accept_alert()


@pytest.mark.xfail(
    strict=True,
    raises=AssertionError,
    reason="Bug: Second name is mandatory, but alert is not visible"
)
def test_add_contact_empty_last_name_negative(authentification):
    contact_page = ContactPage(authentification)
    contact = Contact(
        fake.first_name(),
        "",
        fake.numerify("05#########"),
        fake.email(),
        fake.street_address(),
        fake.sentence(nb_words=2)
    )
    contact_page.create_contact_steps(contact)
    assert contact_page.is_alert_visible()
    assert "не должно быть пустым" in contact_page.get_alert_text()
    contact_page.accept_alert()

@pytest.mark.parametrize(INVALID_CONTACT_FIELDS)
def test_add_contact_empty_phone_negative(authentification, phone):
    contact_page = ContactPage(authentification)
    contact = Contact(
        fake.first_name(),
        fake.last_name(),
        phone,
        fake.email(),
        fake.street_address(),
        fake.sentence(nb_words=2)
    )
    contact_page.create_contact_steps(contact)
    assert contact_page.is_alert_visible()
    assert "Phone number must contain only digits" in contact_page.get_alert_text()
    contact_page.accept_alert()
