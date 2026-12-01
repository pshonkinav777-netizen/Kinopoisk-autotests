def test_find_film_title(kinopoisk_page):
    kinopoisk_page.open_start_page()
    kinopoisk_page.input_film_title()
    title = kinopoisk_page.get_title_displayed()
    title_2 = kinopoisk_page.get_title()
    assert title.is_displayed()
    assert title_2 == 'Интерстеллар'


def test_partial_series_title(kinopoisk_page):
    kinopoisk_page.open_start_page()
    kinopoisk_page.input_partial_series_title()
    title = kinopoisk_page.get_title_displayed()
    title_2 = kinopoisk_page.get_title()
    assert title.is_displayed()
    assert title_2 == 'Игра престолов'


def test_film_profile(kinopoisk_page, film_page):
    kinopoisk_page.open_start_page()
    kinopoisk_page.input_film_title()
    film_page.open_film_profile()
    title = film_page.get_film_title()
    description = film_page.get_film_description()
    poster = film_page.get_film_poster()
    rating = film_page.get_film_rating()
    assert title.is_displayed()
    assert description.is_displayed()
    assert poster.is_displayed()
    assert rating.is_displayed()


def test_film_reviev(kinopoisk_page, film_page, reviev):
    kinopoisk_page.open_start_page()
    kinopoisk_page.input_film_title()
    film_page.open_film_profile()
    reviev.reviev_link()
    reviev.audience_review()
    title = reviev.get_title_reviev_displayed()
    title2 = reviev.get_title_reviev()
    assert title.is_displayed()
    assert title2 == 'Рецензии'


def test_author_profile(kinopoisk_page, film_page, reviev, reviev_author):
    kinopoisk_page.open_start_page()
    kinopoisk_page.input_film_title()
    film_page.open_film_profile()
    reviev.reviev_link()
    author = reviev_author.reviev_autor_profile()
    author_url = author.get_attribute('href')
    assert author_url is not None
    author.click()
    current_url = reviev_author.go()
    assert author_url == current_url
