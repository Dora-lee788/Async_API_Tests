# Async API Tests

## Описание
Проект содержит 10 асинхронных API-тестов на Python с использованием `pytest`, `pytest-asyncio` и `httpx`.

Проверяются:
- регистрация пользователя;
- авторизация;
- просмотр профиля;
- изменение профиля;
- обработка некорректных запросов.

## Структура проекта
- `app/main.py` — FastAPI-приложение.
- `tests/test_api.py` — 10 тестов.
- `tests/conftest.py` — фикстуры.
- `pytest.ini` — настройки pytest.
- `requirements.txt` — зависимости.
- `Test_Report.md` — отчёт о тестировании.

## Запуск

Установить зависимости:

```powershell
pip install -r requirements.txt
```

Запустить тесты:

```powershell
python -m pytest -v
```

## Результат
![Результат тестирования](Screenshots/ResultPYYY.png)







