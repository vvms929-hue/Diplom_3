import allure
import pytest
from selenium import webdriver

from data import Urls
from helpers import create_user, delete_user
from pages.login_page import LoginPage

WINDOW_SIZE = (1920, 1080)


def pytest_addoption(parser):
    # флаг --headless, чтобы гонять без окон
    parser.addoption("--headless", action="store_true", help="Запускать браузеры без окна")


def create_driver(browser, headless):
    # chrome или firefox, по желанию без окна
    if browser == "chrome":
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless=new")
        driver = webdriver.Chrome(options=options)
    else:
        options = webdriver.FirefoxOptions()
        if headless:
            options.add_argument("-headless")
        driver = webdriver.Firefox(options=options)
    driver.set_window_size(*WINDOW_SIZE)
    return driver


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    # каждый тест гоняем и в chrome, и в firefox
    with allure.step(f"Запускаем браузер {request.param}"):
        driver = create_driver(request.param, request.config.getoption("--headless"))
        driver.get(Urls.MAIN)
    yield driver
    driver.quit()


@pytest.fixture
def user():
    # пользователь через API, после теста удаляем
    user = create_user()
    yield user
    delete_user(user["access_token"])


@pytest.fixture
def logged_in_driver(driver, user):
    # браузер, где уже выполнен вход
    LoginPage(driver).login(user["email"], user["password"])
    return driver
