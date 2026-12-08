from selenium.webdriver.common.by import By

OPENED_MODAL = "//section[contains(@class,'Modal_modal_opened')]"  # открытая модалка
INGREDIENT_CARD = "//a[contains(@class,'BurgerIngredient_ingredient')][.//p[text()='{}']]"  # карточка по названию


# Локаторы главной страницы (конструктор)
class MainPageLocators:
    CONSTRUCTOR_TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")  # заголовок «Соберите бургер»
    INGREDIENT = (By.XPATH, INGREDIENT_CARD)  # шаблон: карточка ингредиента по названию
    INGREDIENT_COUNTER = (
        By.XPATH,
        f"{INGREDIENT_CARD}//p[contains(@class,'counter_counter__num')]",
    )  # шаблон: счётчик на карточке ингредиента
    BURGER_BASKET = (By.CSS_SELECTOR, "section[class*='BurgerConstructor_basket']")  # куда перетаскиваем ингредиенты
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")  # кнопка «Оформить заказ»

    # Окно «Детали ингредиента»
    INGREDIENT_MODAL = (By.XPATH, f"{OPENED_MODAL}[.//h2[text()='Детали ингредиента']]")
    INGREDIENT_MODAL_NAME = (By.XPATH, f"{OPENED_MODAL}//p[contains(@class,'text_type_main-medium')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, f"{OPENED_MODAL}//button[contains(@class,'Modal_modal__close')]")

    # Окно с номером заказа
    ORDER_MODAL = (By.XPATH, f"{OPENED_MODAL}[.//p[text()='идентификатор заказа']]")
    ORDER_NUMBER = (By.XPATH, f"{OPENED_MODAL}//h2[contains(@class,'Modal_modal__title')]")
