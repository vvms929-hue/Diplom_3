from selenium.webdriver.common.by import By

OPENED_MODAL = "//section[contains(@class,'Modal_modal_opened')]"  # открытая модалка


# Локаторы главной страницы (конструктор)
class MainPageLocators:
    CONSTRUCTOR_TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")  # заголовок «Соберите бургер»
    FIRST_INGREDIENT_IN_SECTION = (
        By.XPATH,
        "//h2[text()='{}']/following-sibling::ul[1]/a[1]",
    )  # шаблон: первый ингредиент раздела
    INGREDIENT_COUNTER = (By.CSS_SELECTOR, "p[class*='counter_counter__num']")  # счётчик на карточке
    INGREDIENT_NAME = (By.CSS_SELECTOR, "p[class*='BurgerIngredient_ingredient__text']")  # название на карточке
    BURGER_BASKET = (By.CSS_SELECTOR, "section[class*='BurgerConstructor_basket']")  # куда перетаскиваем ингредиенты
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")  # кнопка «Оформить заказ»

    # Окно «Детали ингредиента»
    INGREDIENT_MODAL = (By.XPATH, f"{OPENED_MODAL}[.//h2[text()='Детали ингредиента']]")
    INGREDIENT_MODAL_NAME = (By.XPATH, f"{OPENED_MODAL}//p[contains(@class,'text_type_main-medium')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, f"{OPENED_MODAL}//button[contains(@class,'Modal_modal__close')]")

    # Окно с номером заказа
    ORDER_MODAL = (By.XPATH, f"{OPENED_MODAL}[.//p[text()='идентификатор заказа']]")
    ORDER_NUMBER = (By.XPATH, f"{OPENED_MODAL}//h2[contains(@class,'Modal_modal__title')]")
