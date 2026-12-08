from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webelement import WebElement
import allure


class KinopoiskUi:

    def __init__(self, driver):
        """
        Конструктор класса KinopoiskUi.

        :param driver: WebDriver — объект драйвера Selenium.
        """
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    @allure.step("Открытие страницы Кинопоиска")
    def open_start_page(self) -> None:
        """
        Открывает страницу Кинопоиска и закрывает баннер.

        :return: None, так как метод ничего не возвращает.
        """
        self.driver.get('https://www.kinopoisk.ru')
        try:
            element = self.wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, '[aria-label="Закрыть коммуникацию"]'))
            )
            element.click()
        except Exception as e:
            print("Баннер не найден или произошла другая ошибка: ", e)

    # @allure.step("Открытие страницы Кинопоиска")
    # def open_start_page(self) -> None:
    #     """
    #     Открывает страницу Кинопоиска и закрывает баннер.

    #     :return: None, так как метод ничего не возвращает.
    #     """
    #     self.driver.get('https://www.kinopoisk.ru')
    #     element = self.wait.until(
    #         EC.presence_of_element_located(
    #             (By.CSS_SELECTOR, '[aria-label="Закрыть коммуникацию"]')))
    #     element.click()

    @allure.step("Ввод названия фильма или сериала")
    def input_title(self, title: str) -> None:
        """
        Находит поисковую строку, вводит название и кликает кнопку 'Найти'.

        :param title: Название фильма или сериала для поиска.
        :return: None, так как метод ничего не возвращает.
        """
        search_bar = self.wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, '[aria-controls="suggest-container"]')))
        search_bar.send_keys(title)
        find_button = self.wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, '[aria-label="Найти"]')))
        find_button.click()

    @allure.step("Берет визуальное отображение названия фильма")
    def get_title_displayed(self) -> WebElement:
        """
        Берет локатор визуального отображения названия
        фильма на экране.

        :return: WebElement, представляющий отображение названия фильма
        """
        title = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[@data-tid='45f60312']")))
        return title

    @allure.step("Берет текст названия фильма")
    def get_title(self) -> str:
        """
        Берет локатор текста названия
        фильма и возвращает его.

        :return: str, представляющий текст названия фильма
        """
        title = self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//*[@data-tid='45f60312']")))
        return title.text


class FilmProfile:
    def __init__(self, driver):
        """
        Конструктор класса FilmProfile.

        :param driver: WebDriver — объект драйвера Selenium.
        """
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    @allure.step("Открывает карточку фильма")
    def open_film_profile(self) -> None:
        """
        Находит кнопку перехода на карточку фильма и кликает по ней.

        :return: None, так как метод ничего не возвращает.
        """
        title_button = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[@data-tid='45f60312']")))
        title_button.click()

    @allure.step("Берет постер фильма")
    def get_film_poster(self) -> WebElement:
        """
        Находит локатор постера фильма и возвращает его.

        :return: WebElement, представляющий отображение постера фильма
        """
        poster = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[@data-tid='d813cf42']")))
        return poster

    @allure.step("Берет рейтинг фильма")
    def get_film_rating(self) -> WebElement:
        """
        Находит локатор рейтинга фильма и возвращает его.

        :return: WebElement, представляющий отображение рейтинга фильма
        """
        rating = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[@data-tid='939058a8']")))
        return rating

    @allure.step("Берет название фильма")
    def get_film_title(self) -> WebElement:
        """
        Находит локатор названия фильма и возвращает его.

        :return: WebElement, представляющий отображение названия фильма
        """
        title = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[@data-tid='75209b22']")))
        return title

    @allure.step("Берет описание фильма")
    def get_film_description(self) -> WebElement:
        """
        Находит локатор описания фильма и возвращает его.

        :return: WebElement, представляющий отображение описания фильма
        """
        description = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[@data-tid='bfd38da2']")))
        return description


class FilmReview:
    def __init__(self, driver):
        """
        Конструктор класса FilmReview.

        :param driver: WebDriver — объект драйвера Selenium.
        """
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    @allure.step("Ссылка на рецензии")
    def reviev_link(self) -> None:
        """
        Находит ссылку на рецензии и кликает на нее.

        :return: None, так как метод ничего не возвращает.
        """
        reviev_button = self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//*[@data-tid='d87cf2dd']")))
        reviev_button.click()

    @allure.step("Кнопка 'Рецензии зрителей'")
    def audience_review(self) -> None:
        """
        Находит кнопку 'Рецензии зрителей' и кликает на нее.

        :return: None, так как метод ничего не возвращает.
        """
        reviev = self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//a[contains(text(), 'Рецензии зрителей')]")))
        reviev.click()

    @allure.step("Получение элемента 'Рецензии'")
    def get_title_reviev_displayed(self) -> WebElement:
        """
        Находит элемент 'Рецензии' и возвращает его.

        :return: WebElement, представляющий отображение описания фильма
        """
        title_reviev = self.wait.until(EC.visibility_of_element_located(
            (By.XPATH, "//h1[@class='"
             "breadcrumbs__head']/div[contains(text(), 'Рецензии')]")))
        return title_reviev

    @allure.step("Получение текста в элементе 'Рецензии'")
    def get_title_reviev(self) -> str:
        """
        Берет локатор элемента и возвращает его текст.

        :return: str, представляющий текст элемента
        """
        title_reviev = self.wait.until(EC.visibility_of_element_located(
            (By.XPATH, "//h1[@class='"
             "breadcrumbs__head']/div[contains(text(), 'Рецензии')]")))
        return title_reviev.text


class RevievAuthor:

    def __init__(self, driver):
        """
        Конструктор класса RevievAuthor.

        :param driver: WebDriver — объект драйвера Selenium.
        """
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    @allure.step("Профиль автора рецензии")
    def reviev_autor_profile(self) -> WebElement:
        '''
        Возвращает элемент профиля пользователя.

        :return: WebElement, представляющий элемент профиля пользователя.
        '''
        profile = self.wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, 'a[href*="/user/"]')))
        return profile

    @allure.step("Текущий URL страницы")
    def go(self) -> str:
        """
        Возвращает текущий URL страницы пользователя.

        :return: str, представляющий текст URL
        """
        self.wait.until(EC.url_contains('/user/'))
        return self.driver.current_url
