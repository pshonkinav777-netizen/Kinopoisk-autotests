import pytest
from selenium import webdriver
from pages.KinopoiskUI import KinopoiskUi
from pages.KinopoiskUI import FilmProfile
from pages.KinopoiskUI import FilmReview
from pages.KinopoiskUI import RevievAuthor
from api.kinopoisk_api import KinopoiskApi


@pytest.fixture
def driver():
    """
    Фикстура для инициализации и завершения работы драйвера.
    """
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def kinopoisk_page(driver):
    """
    фикстура kinopoisk_page создает и возвращает объект KinopoiskUi,
    используя переданный driver
    """
    return KinopoiskUi(driver)


@pytest.fixture
def film_page(driver):
    """
    фикстура film_page создает и возвращает объект FilmProfile,
    используя переданный driver
    """
    return FilmProfile(driver)


@pytest.fixture
def reviev(driver):
    """
    reviev создает и возвращает объект FilmReview,
    используя переданный driver
    """
    return FilmReview(driver)


@pytest.fixture
def reviev_author(driver):
    """
    reviev_author создает и возвращает объект RevievAuthor,
    используя переданный driver
    """
    return RevievAuthor(driver)


@pytest. fixture
def api():
    """
    api создает объект KinopoiskApi, который является клиентом для работы с API
    """
    client = KinopoiskApi(base_url='https://api.poiskkino.dev/v1.5')
    yield client
    client.close()
