import allure
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from locators.base_page_locators import BasePageLocators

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

    def wait(self, timeout=15):
        return WebDriverWait(self.driver, timeout)

    def find_visible(self, locator):
        return self.wait().until(expected_conditions.visibility_of_element_located(locator))

    def find_all_present(self, locator):
        return self.wait().until(expected_conditions.presence_of_all_elements_located(locator))

    def click(self, locator):
        self.click_element(self.wait().until(expected_conditions.element_to_be_clickable(locator)))

    def click_element(self, element):
        # в Firefox оверлей модалки ещё долю секунды перекрывает кнопки, поэтому кликаем повторно
        WebDriverWait(self.driver, 15, ignored_exceptions=[ElementClickInterceptedException]).until(
            lambda driver: element.click() or True
        )

    def send_keys(self, locator, text):
        self.find_visible(locator).send_keys(text)

    def get_text(self, locator):
        return self.find_visible(locator).text

    def is_visible(self, locator):
        return self.find_visible(locator).is_displayed()

    def is_invisible(self, locator):
        return self.wait().until(expected_conditions.invisibility_of_element_located(locator))

    def wait_url(self, url):
        self.wait().until(expected_conditions.url_to_be(url))

    @allure.step("Получаем адрес текущей страницы")
    def get_current_url(self):
        return self.driver.current_url

    def wait_modal_closed(self):
        self.wait().until(expected_conditions.invisibility_of_element_located(BasePageLocators.OPENED_MODAL))

    def drag_and_drop(self, source, target):
        self.driver.execute_script(DRAG_AND_DROP_JS, source, target)

    def format_locator(self, locator, value):
        method, template = locator
        return method, template.format(value)

    @allure.step("Кликаем на «Конструктор» в шапке")
    def click_constructor_link(self):
        self.click(BasePageLocators.CONSTRUCTOR_LINK)

    @allure.step("Кликаем на «Лента заказов» в шапке")
    def click_feed_link(self):
        self.click(BasePageLocators.FEED_LINK)
