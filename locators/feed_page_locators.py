from selenium.webdriver.common.by import By


# Локаторы ленты заказов
class FeedPageLocators:
    FEED_TITLE = (By.XPATH, "//h1[text()='Лента заказов']")  # заголовок «Лента заказов»
    TOTAL_COUNTER = (
        By.XPATH,
        "//p[text()='Выполнено за все время:']/following-sibling::p[contains(@class,'OrderFeed_number')]",
    )  # счётчик «Выполнено за всё время»
    TODAY_COUNTER = (
        By.XPATH,
        "//p[text()='Выполнено за сегодня:']/following-sibling::p[contains(@class,'OrderFeed_number')]",
    )  # счётчик «Выполнено за сегодня»
    IN_PROGRESS_ORDERS = (By.CSS_SELECTOR, "ul[class*='OrderFeed_orderListReady'] li")  # номера в блоке «В работе»
    FEED_ORDERS = (By.CSS_SELECTOR, "ul[class*='OrderFeed_list'] li")  # карточки заказов слева
