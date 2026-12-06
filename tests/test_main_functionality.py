import allure
import pytest

from data import Ingredients, Urls
from pages.feed_page import FeedPage
from pages.main_page import MainPage


@allure.feature("Основная функциональность")
class TestMainFunctionality:

    @allure.title("Клик на «Конструктор» открывает конструктор")
    def test_click_constructor_opens_constructor(self, driver):
        main_page = MainPage(driver)
        main_page.open(Urls.FEED)

        main_page.click_constructor_link()

        assert main_page.wait_url(Urls.MAIN) == Urls.MAIN
        assert main_page.is_constructor_opened()

    @allure.title("Клик на «Лента заказов» открывает ленту заказов")
    def test_click_feed_opens_feed(self, driver):
        feed_page = FeedPage(driver)

        feed_page.click_feed_link()

        assert feed_page.wait_url(Urls.FEED) == Urls.FEED
        assert feed_page.is_feed_opened()

    @allure.title("Клик на ингредиент открывает окно с его деталями")
    def test_click_ingredient_opens_details(self, driver):
        main_page = MainPage(driver)
        ingredient_name = main_page.get_ingredient_name(Ingredients.BUN)

        main_page.click_ingredient(Ingredients.BUN)

        assert main_page.is_ingredient_modal_opened()
        assert main_page.get_ingredient_modal_name() == ingredient_name

    @allure.title("Окно с деталями ингредиента закрывается кликом по крестику")
    def test_close_ingredient_details_by_cross(self, driver):
        main_page = MainPage(driver)
        main_page.click_ingredient(Ingredients.BUN)
        main_page.is_ingredient_modal_opened()

        main_page.close_modal()

        assert main_page.is_ingredient_modal_closed()

    @allure.title("При добавлении ингредиента из раздела «{section}» его счётчик увеличивается")
    @pytest.mark.parametrize(
        "section, added_count",
        [(Ingredients.BUN, 2), (Ingredients.SAUCE, 1), (Ingredients.FILLING, 1)],
        ids=["bun", "sauce", "filling"],
    )
    def test_add_ingredient_increases_counter(self, driver, section, added_count):
        main_page = MainPage(driver)
        expected_counter = main_page.get_ingredient_counter(section) + added_count

        main_page.add_ingredient_to_burger(section)

        assert main_page.wait_ingredient_counter(section, expected_counter) == expected_counter
