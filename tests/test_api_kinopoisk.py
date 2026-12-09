import allure
import pytest

ENDPOINT_1 = '/movie/search?page=1&limit=1&query="Интерстеллар"'
ENDPOINT_2 = '/movie/search?page=1&limit=1&query="Брат 4"'
ENDPOINT_3 = '/movie/258687'
ENDPOINT_4 = '/movie?selectFields=rating&id=258687&limit=10&withCount=false'
ENDPOINT_5 = '/movie?selectFields=rating&id=&limit=10&withCount=false'


@allure.suite("Тестирование Кинопоиска API")
@allure.title("Поиск фильма по названию")
@allure.description("Тест проверяет корректность передачи"
                    "запроса поиска фильма по названию")
@allure.feature("КиноПоиск")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.api
def test_serch_film_by_title(api):
    """
    Тест проверяет корректность передачи
    запроса поиска фильма по названию
    """
    with allure.step("Отправка GET запроса"):
        resp = api.get(ENDPOINT_1)
    with allure.step("Проверка статус кода"):
        assert resp.status_code == 200
    with allure.step(
            "Создание переменной data с преобразованным JSON в python-объект"):
        data = resp.json()
    with allure.step("Проверка что data является либо словарем, либо списком"):
        assert isinstance(data, (dict, list))
    with allure.step("Проверка названия фильма в ответе"):
        assert 'Интерстеллар' in resp.text


@allure.suite("Тестирование Кинопоиска API")
@allure.title("Поиск несуществующего фильма(негативный)")
@allure.description("Тест проверяет корректность передачи"
                    "запроса поиска фильма по несуществующему названию"
                    "и сравнивает корректность ответа")
@allure.feature("КиноПоиск")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.api
def test_serch_film_by_title_negative(api):
    """
    Тест проверяет корректность передачи
    запроса поиска фильма по несуществующему названию
    и сравнивает корректность ответа
    """
    with allure.step("Отправка GET запроса"):
        resp = api.get(ENDPOINT_2)
    with allure.step("Проверка статус кода"):
        assert resp.status_code == 200
    with allure.step(
            "Создание переменной data с преобразованным JSON в python-объект"):
        data = resp.json()
    with allure.step("Проверка что data является либо словарем, либо списком"):
        assert isinstance(data, (dict, list))
    with allure.step("Проверка что результат поиска на странице равен 0"):
        assert data.get("total") == 0


@allure.suite("Тестирование Кинопоиска API")
@allure.title("Поиск фильма по ID")
@allure.description("Тест проверяет корректность передачи"
                    "запроса поиска фильма по ID")
@allure.feature("КиноПоиск")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.api
def test_serch_film_by_id(api):
    """
    Тест проверяет корректность передачи
    запроса поиска фильма по ID
    """
    with allure.step("Отправка GET запроса"):
        resp = api.get(ENDPOINT_3)
    with allure.step("Проверка статус кода"):
        assert resp.status_code == 200
    with allure.step(
            "Создание переменной data с преобразованным JSON в python-объект"):
        data = resp.json()
    with allure.step("Проверка что data является либо словарем, либо списком"):
        assert isinstance(data, (dict, list))
    with allure.step("Проверка ID в ответе равен отправленному"):
        assert data.get("id") == 258687
    with allure.step("Проверка названия фильма актуально отправленному ID"):
        assert data.get("name") == 'Интерстеллар'


@allure.suite("Тестирование Кинопоиска API")
@allure.title("Получение и проверка рейтинга фильма")
@allure.description("Тест проверяет корректность передачи"
                    "запроса на получение и проверку рейтинга фильма")
@allure.feature("КиноПоиск")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.api
def test_get_rating_by_id(api):
    """
    Тест проверяет корректность передачи
    запроса на получение и проверку рейтинга фильма
    """
    with allure.step("Отправка GET запроса"):
        resp = api.get(ENDPOINT_4)
    with allure.step("Проверка статус кода"):
        assert resp.status_code == 200
    with allure.step(
            "Создание переменной data с преобразованным JSON в python-объект"):
        data = resp.json()
    with allure.step("Проверка что data является либо словарем, либо списком"):
        assert isinstance(data, (dict, list))
    with allure.step(
            "Создание переменной docs с получением списка рейтингов"):
        docs = data.get("docs", [])
        assert isinstance(docs, list)
    for doc in docs:
        rating = doc.get("rating", {})
        with allure.step("Проверка filmCritics rating"):
            assert api.is_rating_valid_10(
                rating.get(
                    "filmCritics", -1)), "filmCritics rating is out of range"
        with allure.step("Проверка IMDB rating"):
            assert api.is_rating_valid_10(
                rating.get("imdb", -1)), "IMDB rating is out of range"
        with allure.step("Проверка KP rating"):
            assert api.is_rating_valid_10(
                rating.get("kp", -1)), "KP rating is out of range"
        with allure.step("Проверка Russian Film Critics rating"):
            assert api.is_rating_valid_100(
                rating.get(
                    "russianFilmCritics", -1)
                    ), "Russian Film Critics rating is out of range"


@allure.suite("Тестирование Кинопоиска API")
@allure.title("Получение рейтинга фильма с пустым ID(негативный)")
@allure.description("Тест проверяет корректность передачи"
                    "запроса на получение и проверку"
                    " рейтинга фильма с пустым ID")
@allure.feature("КиноПоиск")
@allure.severity(allure.severity_level.MINOR)
@pytest.mark.api
def test_rating_with_empty_id(api):
    """
    Тест проверяет корректность передачи
    запроса на получение и проверку
    рейтинга фильма с пустым ID
    """
    with allure.step("Отправка GET запроса"):
        resp = api.get(ENDPOINT_5)
    with allure.step("Проверка статус кода"):
        assert resp.status_code == 400
    with allure.step(
            "Создание переменной data с преобразованным JSON в python-объект"):
        data = resp.json()
    with allure.step("Проверка что data является либо словарем, либо списком"):
        assert isinstance(data, (dict, list))
    with allure.step("Получение сообщения из ответа "
                     "и сравнение его с актуальным"):
        expected_messages = [
            "Поле id должно быть числом или массивом чисел!",
            "Значение поля id должно быть в диапазоне от 250 до 99999999!"]
        actual_messages = data.get("message", [])
        for message in expected_messages:
            assert message in actual_messages, \
                f"Message '{message}' not found in response"
