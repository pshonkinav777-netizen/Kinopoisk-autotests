import pytest
from selenium import webdriver
from pages.KinopoiskUI import KinopoiskUi
from pages.KinopoiskUI import FilmProfile
from pages.KinopoiskUI import FilmReview
from pages.KinopoiskUI import RevievAuthor
from api.kinopoisk_api import KinopoiskApi


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def kinopoisk_page(driver):
    return KinopoiskUi(driver)


@pytest.fixture
def film_page(driver):
    return FilmProfile(driver)


@pytest.fixture
def reviev(driver):
    return FilmReview(driver)


@pytest.fixture
def reviev_author(driver):
    return RevievAuthor(driver)


@pytest. fixture
def api():
    client = KinopoiskApi(base_url='https://api.poiskkino.dev/v1.5')
    yield client
    client.close()
