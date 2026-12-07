import allure

from data import Ingredients
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage

ORDER_NUMBER_PLACEHOLDER = "9999"  # заглушка в окне заказа, пока не пришёл настоящий номер


# Главная страница (конструктор)
class MainPage(BasePage):

    def get_ingredient(self, section):
        return self.find_visible(self.format_locator(MainPageLocators.FIRST_INGREDIENT_IN_SECTION, section))

    @allure.step("Проверяем, что открыт конструктор")
    def is_constructor_opened(self):
        return self.is_visible(MainPageLocators.CONSTRUCTOR_TITLE)

    @allure.step("Получаем название первого ингредиента в разделе «{section}»")
    def get_ingredient_name(self, section):
        return self.get_ingredient(section).find_element(*MainPageLocators.INGREDIENT_NAME).text

    @allure.step("Получаем счётчик первого ингредиента в разделе «{section}»")
    def get_ingredient_counter(self, section):
        return int(self.get_ingredient(section).find_element(*MainPageLocators.INGREDIENT_COUNTER).text)

    @allure.step("Кликаем на первый ингредиент в разделе «{section}»")
    def click_ingredient(self, section):
        self.click_element(self.get_ingredient(section))

    @allure.step("Проверяем, что окно с деталями ингредиента открыто")
    def is_ingredient_modal_opened(self):
        return self.is_visible(MainPageLocators.INGREDIENT_MODAL)

    @allure.step("Проверяем, что окно с деталями ингредиента закрыто")
    def is_ingredient_modal_closed(self):
        return self.is_invisible(MainPageLocators.INGREDIENT_MODAL)

    @allure.step("Получаем название ингредиента в окне деталей")
    def get_ingredient_modal_name(self):
        return self.get_text(MainPageLocators.INGREDIENT_MODAL_NAME)

    @allure.step("Закрываем модальное окно крестиком")
    def close_modal(self):
        self.click(MainPageLocators.MODAL_CLOSE_BUTTON)
        self.wait_modal_closed()

    @allure.step("Перетаскиваем первый ингредиент из раздела «{section}» в конструктор")
    def add_ingredient_to_burger(self, section):
        self.drag_and_drop(self.get_ingredient(section), self.find_visible(MainPageLocators.BURGER_BASKET))

    @allure.step("Ждём, что счётчик ингредиента из раздела «{section}» изменится (было {previous})")
    def wait_ingredient_counter_changed(self, section, previous):
        self.wait().until(lambda driver: self.get_ingredient_counter(section) != previous)
        return self.get_ingredient_counter(section)

    @allure.step("Оформляем заказ и получаем его номер")
    def make_order(self):
        self.add_ingredient_to_burger(Ingredients.BUN)
        self.add_ingredient_to_burger(Ingredients.FILLING)
        self.click(MainPageLocators.ORDER_BUTTON)
        self.find_visible(MainPageLocators.ORDER_MODAL)
        self.wait().until(
            lambda driver: self.get_text(MainPageLocators.ORDER_NUMBER) not in ("", ORDER_NUMBER_PLACEHOLDER)
        )
        order_number = self.get_text(MainPageLocators.ORDER_NUMBER)
        self.close_modal()
        return order_number
