# Configuración global de pytest
# Aquí se agregarán los fixtures para navegadores y screenshots

import pytest
from selenium import webdriver
from src.pages.login_page import LoginPage
import allure

def pytest_addoption(parser):
	parser.addoption(
		"--browser",
		action="store",
		default="chrome",
		help="Navegador a usar: chrome o firefox"
	)

@pytest.fixture
def browser(request):
	browser_name = request.config.getoption("--browser")
	if browser_name == "firefox":
		driver = webdriver.Firefox()
	else:
		driver = webdriver.Chrome()
	driver.maximize_window()
	yield driver
	driver.quit()

@pytest.fixture
def login_page(browser):
	page = LoginPage(browser)
	page.go_to_login()
	return page

# Hook para agregar el label del navegador a cada escenario en Allure
@pytest.hookimpl(tryfirst=True)
def pytest_bdd_before_scenario(request, feature, scenario):
	browser_name = request.config.getoption("--browser")
	allure.dynamic.label("browser", browser_name)
	allure.dynamic.title(f"{scenario.name} [{browser_name}]")

# Hook para tomar y adjuntar pantallazos en cada paso
@pytest.hookimpl(tryfirst=True)
def pytest_bdd_after_step(request, feature, scenario, step, step_func, step_func_args):
	browser = request.getfixturevalue('browser')
	browser_name = request.config.getoption("--browser")
	from src.utils.screenshots import take_screenshot
	step_name = step.name.replace(' ', '_')
	screenshot_path = take_screenshot(browser, step_name, browser_name)
	with open(screenshot_path, "rb") as image_file:
		allure.attach(image_file.read(), name=step_name, attachment_type=allure.attachment_type.PNG)
