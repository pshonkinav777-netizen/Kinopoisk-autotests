import requests
import allure
import os
from dotenv import load_dotenv
load_dotenv()


class KinopoiskApi:

    def __init__(self, base_url):
        """
        Инициализирует объект с базовым URL
        и создаёт сессию с заголовками для аутентификации.

        :param base_url: Базовый URL для API.
        """
        self.base_url = base_url
        self.session = requests.Session()
        token = os.getenv('TOKEN')
        self.session.headers.update({
            "Accept": "application/json",
            "X-API-KEY": token
            })

    @allure.step("Отправка GET запроса с базовым URL "
                 "и эндпоинтом подходящим для теста")
    def get(self, endpoint, params=None) -> str:
        """
        Отправляет запрос и получает ответ.

        :return: str, представляющий текст JSON
        """

        url = f'{self.base_url}{endpoint}'
        response = self.session.get(
            url,
            params=params,
            timeout=15
        )
        return response

    def close(self):
        self.session.close()

    @allure.step("Получение рейтинга от 0 до 10")
    def is_rating_valid_10(self, rating: float) -> bool:
        """
        Получает рейтинг фильма.

        :return: bool, True если рейтинг в диапазоне от 0 до 10, иначе False.
        """
        if rating is None or not isinstance(rating, (int, float)):
            return False
        return 0 <= rating <= 10

    @allure.step("Получение рейтинга от 0 до 100")
    def is_rating_valid_100(self, rating: float) -> bool:
        """
        Получает рейтинг фильма.

        :return: bool, True если рейтинг в диапазоне от 0 до 100, иначе False.
        """
        if rating is None or not isinstance(rating, (int, float)):
            return False
        return 0 <= rating <= 100
