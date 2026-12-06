BASE_URL = "https://stellarburgers.education-services.ru"
API_URL = f"{BASE_URL}/api"


# Адреса страниц
class Urls:
    MAIN = f"{BASE_URL}/"
    LOGIN = f"{BASE_URL}/login"
    FEED = f"{BASE_URL}/feed"


# Ручки API для создания и удаления пользователя
class ApiUrls:
    REGISTER = f"{API_URL}/auth/register"
    USER = f"{API_URL}/auth/user"


# Разделы конструктора
class Ingredients:
    BUN = "Булки"
    SAUCE = "Соусы"
    FILLING = "Начинки"
