
ENDPOINT_1 = '/movie/search?page=1&limit=1&query="Интерстеллар"'
ENDPOINT_2 = '/movie/search?page=1&limit=1&query="Брат 4"'
ENDPOINT_3 = '/movie/258687'
ENDPOINT_4 = '/movie?selectFields=rating&id=258687&limit=10&withCount=false'
ENDPOINT_5 = '/movie?selectFields=rating&id=&limit=10&withCount=false'


def test_serch_film_by_title(api):
    resp = api.get(ENDPOINT_1)
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, (dict, list))
    assert 'Интерстеллар' in resp.text


def test_serch_film_by_title_negative(api):
    resp = api.get(ENDPOINT_2)
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, (dict, list))
    assert data.get("total") == 0


def test_serch_film_by_id(api):
    resp = api.get(ENDPOINT_3)
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, (dict, list))
    assert data.get("id") == 258687
    assert data.get("name") == 'Интерстеллар'


def test_get_rating_by_id(api):
    resp = api.get(ENDPOINT_4)
    assert resp.status_code == 200
    data = resp.json()
    assert isinstance(data, (dict, list))
    docs = data.get("docs", [])
    assert isinstance(docs, list)
    for doc in docs:
        rating = doc.get("rating", {})
    assert api.is_rating_valid_10(
        rating.get("filmCritics", -1)), "filmCritics rating is out of range"
    assert api.is_rating_valid_10(
        rating.get("imdb", -1)), "IMDB rating is out of range"
    assert api.is_rating_valid_10(
        rating.get("kp", -1)), "KP rating is out of range"
    assert api.is_rating_valid_100(
        rating.get(
            "russianFilmCritics", -1)
            ), "Russian Film Critics rating is out of range"


def test_rating_with_empty_id(api):
    resp = api.get(ENDPOINT_5)
    assert resp.status_code == 400
    data = resp.json()
    assert isinstance(data, (dict, list))
    expected_messages = [
        "Поле id должно быть числом или массивом чисел!",
        "Значение поля id должно быть в диапазоне от 250 до 99999999!"]
    actual_messages = data.get("message", [])
    for message in expected_messages:
        assert message in actual_messages, \
            f"Message '{message}' not found in response"
