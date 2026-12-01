from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class KinopoiskUi:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def open_start_page(self):
        self.driver.get('https://www.kinopoisk.ru')
        element = self.wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, '[aria-label="Закрыть коммуникацию"]')))
        element.click()

    def input_film_title(self):
        search_bar = self.wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, '[aria-controls="suggest-container"]')))
        search_bar.send_keys('Интерстеллар')
        find_button = self.wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, '[aria-label="Найти"]')))
        find_button.click()

    def input_partial_series_title(self):
        search_bar = self.wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, '[aria-controls="suggest-container"]')))
        search_bar.send_keys('Игра')
        find_button = self.wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, '[aria-label="Найти"]')))
        find_button.click()

    def get_title_displayed(self):
        title = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[@data-tid='45f60312']")))
        return title

    def get_title(self):
        title = self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//*[@data-tid='45f60312']")))
        return title.text


class FilmProfile:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def open_film_profile(self):
        title_button = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[@data-tid='45f60312']")))
        title_button.click()

    def get_film_poster(self):
        poster = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[@data-tid='d813cf42']")))
        return poster

    def get_film_rating(self):
        rating = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[@data-tid='939058a8']")))
        return rating

    def get_film_title(self):
        title = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[@data-tid='75209b22']")))
        return title

    def get_film_description(self):
        description = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//*[@data-tid='bfd38da2']")))
        return description


class FilmReview:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def reviev_link(self):
        reviev_button = self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//*[@data-tid='d87cf2dd']")))
        reviev_button.click()

    def audience_review(self):
        reviev = self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//a[contains(text(), 'Рецензии зрителей')]")))
        reviev.click()

    def get_title_reviev_displayed(self):
        title_reviev = self.wait.until(EC.visibility_of_element_located(
            (By.XPATH, "//h1[@class='"
             "breadcrumbs__head']/div[contains(text(), 'Рецензии')]")))
        return title_reviev

    def get_title_reviev(self):
        title_reviev = self.wait.until(EC.visibility_of_element_located(
            (By.XPATH, "//h1[@class='"
             "breadcrumbs__head']/div[contains(text(), 'Рецензии')]")))
        return title_reviev.text


class RevievAuthor:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def reviev_autor_profile(self):
        profile = self.wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, 'a[href*="/user/"]')))
        return profile

    def go(self):
        self.wait.until(EC.url_contains('/user/'))
        return self.driver.current_url
