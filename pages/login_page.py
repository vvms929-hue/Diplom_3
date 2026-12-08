import allure

from data import Urls
from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage


# Страница входа
class LoginPage(BasePage):

    @allure.step("Входим под пользователем {email}")
    def login(self, email, password):
        self.open(Urls.LOGIN)
        self.send_keys(LoginPageLocators.EMAIL_INPUT, email)
        self.send_keys(LoginPageLocators.PASSWORD_INPUT, password)
        self.click(LoginPageLocators.LOGIN_BUTTON)
        self.wait_url(Urls.MAIN)
