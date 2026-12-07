import allure

from pages.feed_page import FeedPage
from pages.main_page import MainPage


@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.title("При создании заказа счётчик «Выполнено за всё время» увеличивается")
    def test_new_order_increases_total_counter(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        feed_page = FeedPage(logged_in_driver)
        feed_page.click_feed_link()
        total_before = feed_page.get_total_counter()

        feed_page.click_constructor_link()
        main_page.make_order()
        main_page.click_feed_link()

        assert feed_page.wait_total_counter_changed(total_before) > total_before

    @allure.title("При создании заказа счётчик «Выполнено за сегодня» увеличивается")
    def test_new_order_increases_today_counter(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        feed_page = FeedPage(logged_in_driver)
        feed_page.click_feed_link()
        today_before = feed_page.get_today_counter()

        feed_page.click_constructor_link()
        main_page.make_order()
        main_page.click_feed_link()

        assert feed_page.wait_today_counter_changed(today_before) > today_before

    @allure.title("Номер нового заказа появляется в разделе «В работе»")
    def test_new_order_appears_in_progress(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        feed_page = FeedPage(logged_in_driver)

        order_number = main_page.make_order()
        main_page.click_feed_link()

        assert int(order_number) in feed_page.wait_order_in_progress(order_number)
