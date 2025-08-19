import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from src.pages.login_page import LoginPage

scenarios('../features/login.feature')

@given('que el usuario está en la página de login "https://the-internet.herokuapp.com/login"')
def go_to_login(login_page):
    login_page.go_to_login()

@when(parsers.cfparse('el usuario introduce el nombre de usuario "{username}"'))
def enter_username(login_page, username):
    login_page.set_username(username)

@when(parsers.cfparse('la contraseña "{password}"'))
def enter_password(login_page, password):
    login_page.set_password(password)

@when('hace clic en el botón "Login"')
def click_login(login_page):
    login_page.submit()

@then(parsers.cfparse('el sistema redirige a la página segura "{secure_path}"'))
def redirected_to_secure(login_page, secure_path):
    assert secure_path in login_page.driver.current_url

@then(parsers.cfparse('muestra el mensaje de confirmación "{message}"'))
def check_success_message(login_page, message):
    assert message in login_page.get_success_message()

@then(parsers.cfparse('el sistema muestra el mensaje de error "{error_message}"'))
def check_error_message(login_page, error_message):
    assert error_message in login_page.get_error_message()
