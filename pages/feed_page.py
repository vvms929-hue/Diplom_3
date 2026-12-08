import allure

from locators.feed_page_locators import FeedPageLocators
from pages.base_page import LONG_TIMEOUT, BasePage


# Лента заказов
class FeedPage(BasePage):

    @allure.step("Проверяем, что открыта лента заказов")
    def is_feed_opened(self):
        return self.is_visible(FeedPageLocators.FEED_TITLE)

    @allure.step("Ждём, что в ленте загрузятся заказы")
    def wait_feed_loaded(self):
        # лента грузится по веб-сокету, до этого счётчики показывают 0
        self.wait_elements_present(FeedPageLocators.FEED_ORDERS)

    @allure.step("Получаем счётчик «Выполнено за всё время»")
    def get_total_counter(self):
        self.wait_feed_loaded()
        return int(self.get_text(FeedPageLocators.TOTAL_COUNTER))

    @allure.step("Получаем счётчик «Выполнено за сегодня»")
    def get_today_counter(self):
        self.wait_feed_loaded()
        return int(self.get_text(FeedPageLocators.TODAY_COUNTER))

    @allure.step("Ждём, что счётчик «Выполнено за всё время» изменится (было {previous})")
    def wait_total_counter_changed(self, previous):
        self.wait_feed_loaded()
        return int(self.wait_text_changed(FeedPageLocators.TOTAL_COUNTER, [str(previous), "0"], LONG_TIMEOUT))

    @allure.step("Ждём, что счётчик «Выполнено за сегодня» изменится (было {previous})")
    def wait_today_counter_changed(self, previous):
        self.wait_feed_loaded()
        return int(self.wait_text_changed(FeedPageLocators.TODAY_COUNTER, [str(previous), "0"], LONG_TIMEOUT))

    @allure.step("Ждём, что заказ {order_number} появится в разделе «В работе», и получаем номера оттуда")
    def wait_order_in_progress(self, order_number):
        self.wait_feed_loaded()
        return self.wait_number_in_elements(FeedPageLocators.IN_PROGRESS_ORDERS, order_number, LONG_TIMEOUT)
