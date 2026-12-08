import allure

from data import Ingredients
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage

ORDER_NUMBER_PLACEHOLDER = "9999"  # заглушка в окне заказа, пока не пришёл настоящий номер


# Главная страница (конструктор)
class MainPage(BasePage):

    @allure.step("Проверяем, что открыт конструктор")
    def is_constructor_opened(self):
        return self.is_visible(MainPageLocators.CONSTRUCTOR_TITLE)

    @allure.step("Получаем счётчик ингредиента «{name}»")
    def get_ingredient_counter(self, name):
        return int(self.get_text(self.format_locator(MainPageLocators.INGREDIENT_COUNTER, name)))

    @allure.step("Кликаем на ингредиент «{name}»")
    def click_ingredient(self, name):
        self.click(self.format_locator(MainPageLocators.INGREDIENT, name))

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

    @allure.step("Перетаскиваем ингредиент «{name}» в конструктор")
    def add_ingredient_to_burger(self, name):
        self.drag_and_drop(self.format_locator(MainPageLocators.INGREDIENT, name), MainPageLocators.BURGER_BASKET)

    @allure.step("Ждём, что счётчик ингредиента «{name}» изменится (было {previous})")
    def wait_ingredient_counter_changed(self, name, previous):
        locator = self.format_locator(MainPageLocators.INGREDIENT_COUNTER, name)
        return int(self.wait_text_changed(locator, [str(previous)]))

    @allure.step("Оформляем заказ и получаем его номер")
    def make_order(self):
        self.add_ingredient_to_burger(Ingredients.BUN)
        self.add_ingredient_to_burger(Ingredients.FILLING)
        self.click(MainPageLocators.ORDER_BUTTON)
        self.find_visible(MainPageLocators.ORDER_MODAL)
        order_number = self.wait_text_changed(MainPageLocators.ORDER_NUMBER, ["", ORDER_NUMBER_PLACEHOLDER])
        self.close_modal()
        return int(order_number)
