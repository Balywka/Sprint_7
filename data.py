# Базовые данные
COURIER_BASE = {"firstName": "Saske"}

ORDER_BASE = {
    "firstName": "Иван",
    "lastName": "Иванов",
    "address": "Москва, ул. Ленина, 10",
    "metroStation": "4",
    "phone": "+7 800 555 3535",
    "rentTime": 5,
    "deliveryDate": "2025-12-12",
    "comment": "Домофон не работает"
}
ORDER_COLORS = [None, ["BLACK"], ["GREY"], ["BLACK", "GREY"]]

# Точные сообщения об ошибках (из реального API)
ERROR = {
    "CREATE_NOT_ENOUGH_DATA": "Недостаточно данных для создания учетной записи",
    "LOGIN_NOT_ENOUGH_DATA": "Недостаточно данных для входа",
    "DUPLICATE_LOGIN": "Этот логин уже используется. Попробуйте другой.",
    "COURIER_ACCOUNT_NOT_FOUND": "Учетная запись не найдена",
    "SEARCH_NOT_ENOUGH_DATA": "Недостаточно данных для поиска",
}