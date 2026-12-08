from selenium.webdriver.common.by import By


# Общие локаторы (шапка, модалки)
class BasePageLocators:
    CONSTRUCTOR_LINK = (By.XPATH, "//header//p[text()='Конструктор']/parent::a")  # «Конструктор» в шапке
    FEED_LINK = (By.XPATH, "//header//p[text()='Лента Заказов']/parent::a")  # «Лента заказов» в шапке
    OPENED_MODAL = (By.CSS_SELECTOR, "section[class*='Modal_modal_opened']")  # любая открытая модалка
