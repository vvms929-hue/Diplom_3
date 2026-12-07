import allure

from locators.feed_page_locators import FeedPageLocators
from pages.base_page import BasePage


# Лента заказов
class FeedPage(BasePage):

    @allure.step("Проверяем, что открыта лента заказов")
    def is_feed_opened(self):
        return self.is_visible(FeedPageLocators.FEED_TITLE)

    def wait_feed_loaded(self):
        # лента грузится по веб-сокету, ждём карточки заказов
        self.find_all_present(FeedPageLocators.FEED_ORDERS)

    def _get_counter(self, locator):
        self.wait_feed_loaded()
        return int(self.get_text(locator))

    @allure.step("Получаем счётчик «Выполнено за всё время»")
    def get_total_counter(self):
        return self._get_counter(FeedPageLocators.TOTAL_COUNTER)

    @allure.step("Получаем счётчик «Выполнено за сегодня»")
    def get_today_counter(self):
        return self._get_counter(FeedPageLocators.TODAY_COUNTER)

    @allure.step("Ждём, что счётчик «Выполнено за всё время» изменится (было {previous})")
    def wait_total_counter_changed(self, previous):
        self.wait(30).until(lambda driver: self.get_total_counter() != previous)
        return self.get_total_counter()

    @allure.step("Ждём, что счётчик «Выполнено за сегодня» изменится (было {previous})")
    def wait_today_counter_changed(self, previous):
        self.wait(30).until(lambda driver: self.get_today_counter() != previous)
        return self.get_today_counter()

    def get_in_progress_numbers(self):
        items = self.driver.find_elements(*FeedPageLocators.IN_PROGRESS_ORDERS)
        return [int(item.text) for item in items if item.text.isdigit()]

    @allure.step("Ждём, что заказ {order_number} появится в разделе «В работе»")
    def wait_order_in_progress(self, order_number):
        self.wait_feed_loaded()
        self.wait(30).until(lambda driver: int(order_number) in self.get_in_progress_numbers())
        return self.get_in_progress_numbers()
