from selenium.webdriver.common.by import By


# Локаторы страницы входа
class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")  # поле Email
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")  # поле Пароль
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")  # кнопка «Войти»
