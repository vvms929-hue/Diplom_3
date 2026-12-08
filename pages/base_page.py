import allure
from selenium.common.exceptions import ElementClickInterceptedException, StaleElementReferenceException
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from locators.base_page_locators import BasePageLocators

TIMEOUT = 15  # сколько ждём элементы, секунд
LONG_TIMEOUT = 30  # для ленты заказов, данные приходят по веб-сокету

# drag and drop через JS: ActionChains.drag_and_drop в конструкторе не срабатывает
# (там react-dnd), ни в Chrome, ни в Firefox
DRAG_AND_DROP_JS = """
const [source, target] = arguments;
const dataTransfer = new DataTransfer();
const fire = (element, type) => element.dispatchEvent(
    new DragEvent(type, {bubbles: true, cancelable: true, dataTransfer: dataTransfer})
);
fire(source, 'dragstart');
fire(target, 'dragenter');
fire(target, 'dragover');
fire(target, 'drop');
fire(source, 'dragend');
"""


# Базовая страница
class BasePage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Открываем страницу {url}")
    def open(self, url):
        self.driver.get(url)

    @allure.step("Ищем видимый элемент {locator}")
    def find_visible(self, locator):
        return WebDriverWait(self.driver, TIMEOUT).until(expected_conditions.visibility_of_element_located(locator))

    @allure.step("Ждём, что на странице появятся элементы {locator}")
    def wait_elements_present(self, locator):
        WebDriverWait(self.driver, TIMEOUT).until(expected_conditions.presence_of_all_elements_located(locator))

    @allure.step("Кликаем по элементу {locator}")
    def click(self, locator):
        element = WebDriverWait(self.driver, TIMEOUT).until(expected_conditions.element_to_be_clickable(locator))
        # в Firefox оверлей модалки ещё долю секунды перекрывает кнопки, поэтому кликаем повторно
        WebDriverWait(self.driver, TIMEOUT, ignored_exceptions=[ElementClickInterceptedException]).until(
            lambda driver: element.click() or True
        )

    @allure.step("Вводим текст в поле {locator}")
    def send_keys(self, locator, text):
        self.find_visible(locator).send_keys(text)

    @allure.step("Получаем текст элемента {locator}")
    def get_text(self, locator):
        return self.find_visible(locator).text

    @allure.step("Проверяем, что элемент {locator} виден")
    def is_visible(self, locator):
        return self.find_visible(locator).is_displayed()

    @allure.step("Проверяем, что элемент {locator} скрыт")
    def is_invisible(self, locator):
        return WebDriverWait(self.driver, TIMEOUT).until(expected_conditions.invisibility_of_element_located(locator))

    @allure.step("Ждём, что адрес страницы станет {url}")
    def wait_url(self, url):
        WebDriverWait(self.driver, TIMEOUT).until(expected_conditions.url_to_be(url))

    @allure.step("Получаем адрес текущей страницы")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Ждём, что модальное окно закроется")
    def wait_modal_closed(self):
        WebDriverWait(self.driver, TIMEOUT).until(
            expected_conditions.invisibility_of_element_located(BasePageLocators.OPENED_MODAL)
        )

    @allure.step("Ждём, что текст элемента {locator} станет не из {old_texts}")
    def wait_text_changed(self, locator, old_texts, timeout=TIMEOUT):
        # элемент перерисовывается, поэтому каждый раз ищем его заново
        WebDriverWait(self.driver, timeout, ignored_exceptions=[StaleElementReferenceException]).until(
            lambda driver: driver.find_element(*locator).text not in old_texts
        )
        return self.driver.find_element(*locator).text

    @allure.step("Ждём, что среди элементов {locator} появится номер {number}")
    def wait_number_in_elements(self, locator, number, timeout=TIMEOUT):
        # возвращаем номера на момент, когда нужный появился: дальше список может поменяться
        def numbers_with_expected(driver):
            numbers = [int(element.text) for element in driver.find_elements(*locator) if element.text.isdigit()]
            return numbers if number in numbers else False

        return WebDriverWait(self.driver, timeout, ignored_exceptions=[StaleElementReferenceException]).until(
            numbers_with_expected
        )

    @allure.step("Перетаскиваем {source} в {target}")
    def drag_and_drop(self, source, target):
        self.driver.execute_script(DRAG_AND_DROP_JS, self.find_visible(source), self.find_visible(target))

    @allure.step("Подставляем «{value}» в локатор")
    def format_locator(self, locator, value):
        method, template = locator
        return method, template.format(value)

    @allure.step("Кликаем на «Конструктор» в шапке")
    def click_constructor_link(self):
        self.click(BasePageLocators.CONSTRUCTOR_LINK)

    @allure.step("Кликаем на «Лента заказов» в шапке")
    def click_feed_link(self):
        self.click(BasePageLocators.FEED_LINK)
