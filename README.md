# Kinopoisk-autotests

## Описание

Тестирует функции Кинопоиска такие как:
- Поиск фильма по названию
- Поиск сериала по частичному названию
- Открытие карточки фильма
- Просмотр рецензий
- Переход на страницу автора рецензии
- Тестирование API-взаимодействий сайта


### Шаги
1. Склонировать проект 'git clone https://github.com/pshonkinav777-netizen/Kinopoisk-autotests.git
2. Установить зависимости
3. Запустить тесты 'pytest'
4. Для запуска только UI-тестов 'pytest -m "ui" --alluredir=allure-results '
4. Для запуска только API-тестов 'pytest -m "api" --alluredir=allure-results '
4. Сгенерировать отчет 'allure generate allure-files -o allure-report'
5. Открыть отчет 'allure open allure-report'

### Стек:
- pytest
- selenium
- requests
- python-dotenv
- allure

### Структура:
- ./tests - тесты
- ./pages - описание страниц UI
- ./api - описание страниц API



### Полезные ссылки
- [Подсказка по markdown](https://www.markdownguide.org/basic-syntax/)
- [Генератор gitignore](https://www.toptal.com/developers/gitignore)

### Библиотеки (!)
- pip install pytest
- pip install selenium
- pip install webdriver-manager
- pip install allure-pytest
- pip install requests
- pip install python-dotenv