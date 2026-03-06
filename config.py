# Конфигурация для Yandex Music Artist Exporter
# Добавляй сюда ссылки на плейлисты в старом формате
# или HTML-код iframe из "Поделиться → HTML код"

urls = [
    # Примеры:
    # "https://music.yandex.ru/users/USERNAME/playlists/PLAYLIST_ID",
    # '''<iframe frameborder="0" ... src="..."></iframe>''',
]

# Вывод:
# True - только исполнители (без названий треков)
# False - исполнитель - трек
only_artists = True

# Включить вывод в консоль (True/False)
verbose = True

# Задержка между запросами в секундах (чтобы не было бана)
request_delay = 2

