import pytest
from utils.login_page import LoginPage


def test_valid_login(setup):
    login = LoginPage(setup)
    login.login("Admin", "admin123")
    assert "dashboard" in setup.current_url


def test_invalid_username(setup):
    login = LoginPage(setup)
    login.login("WrongUser", "admin123")
    assert login.get_error_message() == "Invalid credentials"


def test_invalid_password(setup):
    login = LoginPage(setup)
    login.login("Admin", "wrongpass")
    assert login.get_error_message() == "Invalid credentials"


def test_both_invalid(setup):
    login = LoginPage(setup)
    login.login("WrongUser", "wrongpass")
    assert login.get_error_message() == "Invalid credentials"


def test_empty_username(setup):
    login = LoginPage(setup)
    login.login("", "admin123")
    assert login.get_required_message() == "Required"


def test_empty_password(setup):
    login = LoginPage(setup)
    login.login("Admin", "")
    assert login.get_required_message() == "Required"
