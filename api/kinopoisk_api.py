import requests
import os
from dotenv import load_dotenv
load_dotenv()


class KinopoiskApi:

    def __init__(self, base_url):
        self.base_url = base_url
        self.session = requests.Session()
        token = os.getenv('TOKEN')
        self.session.headers.update({
            "Accept": "application/json",
            "X-API-KEY": token
            })

    def get(self, endpoint, params=None):
        url = f'{self.base_url}{endpoint}'
        response = self.session.get(
            url,
            params=params,
            timeout=15
        )
        return response

    def close(self):
        self.session.close()

    def is_rating_valid_10(self, rating: float) -> bool:
        return 0 <= rating <= 10

    def is_rating_valid_100(self, rating: float) -> bool:
        return 0 <= rating <= 100
