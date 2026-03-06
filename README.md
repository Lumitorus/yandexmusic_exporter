# Yandex Music Artist Exporter

Python-скрипт для автоматического экспорта исполнителей из плейлистов Яндекс Музыки в текстовый файл.

## Возможности

- ✅ Экспорт исполнителей из плейлистов старого формата
- ✅ Поддержка iframe HTML-кода из "Поделиться → HTML код"
- ✅ Вывод только исполнителей или в формате "Исполнитель - Трек"
- ✅ Автоматическое удаление дублей
- ✅ Обработка нескольких плейлистов подряд
- ✅ Конфигурируемая задержка между запросами (защита от бана)
- ✅ Нет интерактивного ввода — всё настраивается в config.py

## Требования

- Python 3.6+
- Библиотека `requests` (установится автоматически при первом запуске)

## Установка

1. Скачай или клонируй репозиторий
2. Запусти скрипт — он сам установит зависимости:

```bash
python yme_console.py
```

## Конфигурация

Отредактируй файл [config.py](config.py):

### urls
Массив ссылок на плейлисты в одном из поддерживаемых форматов:

**Старый формат ссылки:**
```python
urls = [
    "https://music.yandex.ru/users/USERNAME/playlists/PLAYLIST_ID",
]
```

**iframe HTML-код** (из "Поделиться → HTML код"):
```python
urls = [
    '''<iframe frameborder="0" allow="clipboard-write" ... src="https://music.yandex.ru/iframe/playlist/username/3">...</iframe>''',
]
```

**Несколько плейлистов:**
```python
urls = [
    "https://music.yandex.ru/users/user1/playlists/12345",
    "https://music.yandex.ru/users/user2/playlists/67890",
    '''<iframe ... src="https://music.yandex.ru/iframe/playlist/user3/5">...</iframe>''',
]
```

### only_artists
- `True` — экспортирует только уникальных исполнителей (по одному разу)
- `False` — экспортирует в формате "Исполнитель - Название трека"

Пример с `only_artists = True`:
```
The Beatles
Pink Floyd
David Bowie
```

Пример с `only_artists = False`:
```
The Beatles - Hey Jude
Pink Floyd - Comfortably Numb
David Bowie - Space Oddity
```

### verbose
- `True` — выводить сообщения о ходе обработки
- `False` — работать тихо

### request_delay
Задержка в секундах между запросами к API Яндекса. По умолчанию 2 секунды.
Увеличь это значение, если получаешь ошибку 403 (Forbidden).

## Пример использования

1. Открой [config.py](config.py):

```python
urls = [
    '''<iframe frameborder="0" allow="clipboard-write" style="border:none;width:614px;height:556px;" width="614" height="556" src="https://music.yandex.ru/iframe/playlist/dalia.islamova/3">...</iframe>''',
]

only_artists = True  # Только исполнители
verbose = True
request_delay = 2
```

2. Запусти скрипт:

```bash
python yme_console.py
```

3. Результат сохранится в файл с названием плейлиста (например, `Мне нравится.txt`)

## Как получить ссылку на плейлист

### Старый формат:
Прямая ссылка на плейлист вида:
```
https://music.yandex.ru/users/USERNAME/playlists/12345
```

### Новый формат или iframe код:
1. Открой плейлист в Яндекс Музыке
2. Нажми "Поделиться"
3. Выбери "HTML код"
4. Скопируй весь код (начинается с `<iframe ...>`)
5. Вставь в массив `urls` в [config.py](config.py)

## Ошибки и решения

### HTTP 403: Forbidden
Яндекс Музыка временно заблокировала IP или сессию. Решения:
- Увеличь `request_delay` в [config.py](config.py) (например, до 5-10 секунд)
- Подожди 30 минут и попробуй снова
- Используй другую сеть или VPN

### Ошибка: "Не удалось распознать ввод"
Проверь, что ссылка в [config.py](config.py) корректна и полная (включая весь iframe для HTML-кода).

### Скрипт ничего не делает
Убедись, что в [config.py](config.py) заполнен массив `urls` — он не должен быть пустым.

## Структура проекта

```
yandexmusic_ispoln_exporter/
├── yme_console.py       # Основной скрипт
├── config.py            # Конфигурация (отредактируй это!)
├── README.md            # Документация
└── *.txt                # Экспортированные плейлисты
```

## Примечания

- Скрипт **не хранит** никакие пароли или приватные данные
- Дубликаты автоматически удаляются
- Каждый запрос к API содержит задержку, чтобы избежать блокировок
- Результаты сохраняются в UTF-8 с переводом строк

## Лицензия

MIT

## Автор

Основано на оригинальном скрипте от aleqsanbr (https://github.com/aleqs/YandexMusicExport)
