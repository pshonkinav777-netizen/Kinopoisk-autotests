import allure
import pytest


@allure.suite("Тестирование Кинопоиска UI")
@allure.title("Поиск фильма по названию")
@allure.description("Тест проверяет корректность ввода названия, "
                    "перехода на страницу фильма и отображения названия")
@allure.feature("КиноПоиск")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.ui
def test_find_film_title(kinopoisk_page):
    """
    Тест проверяет корректность ввода названия,
    перехода на страницу фильма и отображения названия
    """
    with allure.step("Открытие стартовой страницы Кинопоиска"):
        kinopoisk_page.open_start_page()
    with allure.step("Ввод названия фильма в поисковой строке"):
        kinopoisk_page.input_title("Интерстеллар")
    with allure.step("Поиск локаторов отображения и текста названия фильма"):
        title = kinopoisk_page.get_title_displayed()
        title_2 = kinopoisk_page.get_title()
    with allure.step("Проверка того, что название актуально и отображается"):
        assert title.is_displayed()
        assert title_2 == 'Интерстеллар'


@allure.suite("Тестирование Кинопоиска UI")
@allure.title("Поиск сериала по частичному названию")
@allure.description("Тест проверяет корректность ввода частичного названия, "
                    "перехода на страницу сериала и"
                    " отображения полного названия")
@allure.feature("КиноПоиск")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.ui
def test_partial_series_title(kinopoisk_page):
    """
    Тест проверяет корректность ввода частичного названия,
    перехода на страницу сериала и
    отображения полного названия
    """
    with allure.step("Открытие стартовой страницы Кинопоиска"):
        kinopoisk_page.open_start_page()
    with allure.step("Ввод частичного названия сериала в поисковой строке"):
        kinopoisk_page.input_title("Игра")
    with allure.step("Поиск локаторов отображения и текста названия сериала"):
        title = kinopoisk_page.get_title_displayed()
        title_2 = kinopoisk_page.get_title()
    with allure.step("Проверка того, что название актуально и отображается"):
        assert title.is_displayed()
        assert title_2 == 'Игра престолов'


@allure.suite("Тестирование Кинопоиска UI")
@allure.title("Открытие карточки фильма")
@allure.description("Тест проверяет корректность на страницу карточки фильма")
@allure.feature("КиноПоиск")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.ui
def test_film_profile(kinopoisk_page, film_page):
    """
    Тест проверяет корректность на страницу карточки фильма
    """
    with allure.step("Открытие стартовой страницы Кинопоиска"):
        kinopoisk_page.open_start_page()
    with allure.step("Ввод названия фильма в поисковой строке"):
        kinopoisk_page.input_title("Интерстеллар")
    with allure.step("Открытие карточку фильма"):
        film_page.open_film_profile()
    with allure.step("Поиск локаторов отображения названия,"
                     " описания, постера и рейтинга фильма"):
        title = film_page.get_film_title()
        description = film_page.get_film_description()
        poster = film_page.get_film_poster()
        rating = film_page.get_film_rating()
    with allure.step("Проверка отображения актуальных названия, "
                     "постера, описания и рейтинга"):
        assert title.is_displayed()
        assert description.is_displayed()
        assert poster.is_displayed()
        assert rating.is_displayed()


@allure.suite("Тестирование Кинопоиска UI")
@allure.title("Страница рецензий фильма")
@allure.description("Тест проверяет корректность"
                    " перехода на страницу рецензий")
@allure.feature("КиноПоиск")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.ui
def test_film_reviev(kinopoisk_page, film_page, reviev):
    """
    Тест проверяет корректность
    перехода на страницу рецензий
    """
    with allure.step("Открытие стартовой страницы Кинопоиска"):
        kinopoisk_page.open_start_page()
    with allure.step("Ввод названия фильма в поисковой строке"):
        kinopoisk_page.input_title("Интерстеллар")
    with allure.step("Открытие карточки фильма"):
        film_page.open_film_profile()
    with allure.step("Нажатие на ссылку 'Рецензии'"):
        reviev.reviev_link()
    with allure.step("Нажатие на кнопку 'Рецензии зрителей'"):
        reviev.audience_review()
    with allure.step("Поиск локатораов отображения и текста 'Рецензии'"):
        title = reviev.get_title_reviev_displayed()
        title2 = reviev.get_title_reviev()
    with allure.step("Проверка того, что текст 'Рецензии' "
                     "отображается и актуален"):
        assert title.is_displayed()
        assert title2 == 'Рецензии'


@allure.suite("Тестирование Кинопоиска UI")
@allure.title("Переход на страницу автора рецензии")
@allure.description("Тест проверяет корректность "
                    "перехода на страницу автора рецензии")
@allure.feature("КиноПоиск")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.ui
def test_author_profile(kinopoisk_page, film_page, reviev, reviev_author):
    """
    Тест проверяет корректность
    перехода на страницу автора рецензии
    """
    with allure.step("Открытие стартовой страницы Кинопоиска"):
        kinopoisk_page.open_start_page()
    with allure.step("Ввод названия фильма в поисковой строке"):
        kinopoisk_page.input_title("Интерстеллар")
    with allure.step("Открытие карточки фильма"):
        film_page.open_film_profile()
    with allure.step("Нажатие на ссылку рецензий"):
        reviev.reviev_link()
    with allure.step("Получение ссылки на профиль автора"):
        author = reviev_author.reviev_autor_profile()
        author_url = author.get_attribute('href')
        assert author_url is not None
    with allure.step("Переход на страницу автора"):
        author.click()
        current_url = reviev_author.go()
    with allure.step("Проверка что URL автора совпадает с актуальным"):
        assert author_url == current_url
