# Docker-инструкция

## Docker Compose (рекомендуется)

Готовые образы загружаются с Docker Hub:

```bash
# Запуск
docker-compose up

# Запуск в фоновом режиме
docker-compose up -d

# Остановка
docker-compose down
```

Фронтенд доступен по адресу: [http://localhost:80](http://localhost:80)
Бэкенд API доступен по адресу: [http://localhost:5000](http://localhost:5000)

## Образы на Docker Hub

| Образ | Реестр |
|---|---|
| `elenabel/python-test-app:latest` | [Docker Hub](https://hub.docker.com/r/elenabel/python-test-app) |
| `elenabel/python-test-frontend:latest` | [Docker Hub](https://hub.docker.com/r/elenabel/python-test-frontend) |

```bash
# Поиск образов
docker search elenabel

# Проверка доступных образов
docker images elenabel
```

## Сборка образа (отдельно)

```bash
docker build -t python-test-app .
```

## Проверка созданного образа

```bash
docker images python-test-app
```

## Обновление образа

Если вы изменили код в `app.py`, пересоберите образ и перезапустите контейнер:

```bash
# Пересборка образа
docker build -t python-test-app .

# Остановка и удаление старого контейнера
docker stop python-app
docker rm python-app

# Запуск нового контейнера
docker run -d -p 5000:5000 --name python-app python-test-app
```

## Запуск контейнера

### В фоновом режиме

```bash
docker run -d -p 5000:5000 --name python-app python-test-app
```

### В интерактивном режиме

```bash
docker run -it -p 5000:5000 --name python-app python-test-app
```

### С переменными окружения

```bash
docker run -d -p 5000:5000 -e PORT=8000 --name python-app python-test-app
```

## Тестирование приложения

### Через браузер

- [http://localhost:5000](http://localhost:5000) — главная страница с JSON-информацией:
  - `message`
  - `timestamp`
  - `python_version`
  - `platform`
  - `container_id`
  - `environment`

- [http://localhost:5000/health](http://localhost:5000/health) — эндпоинт здоровья:
  - `status`: healthy
  - `timestamp`

- [http://localhost:5000/info](http://localhost:5000/info) — информация о системе:
  - Версия Python
  - Платформа
  - Архитектура
  - Процессор
  - Имя хоста
  - Рабочая папка
  - Пользователь

- [http://localhost:5000/multiply/6/7](http://localhost:5000/multiply/6/7) — умножение:
  - `result` — результат умножения

- [http://localhost:5000/divide/10/2](http://localhost:5000/divide/10/2) — деление:
  - `result` — результат деления

### Фронтенд (через браузер)

Откройте [http://localhost:80](http://localhost:80) — страница с блоками для каждого эндпоинта:

Страница содержит 5 блоков, по одному для каждого эндпоинта:

| Блок | Описание |
|---|---|
| `/` | Общая информация о приложении |
| `/health` | Проверка работоспособности |
| `/info` | Версия Python, платформа, архитектура |
| `/multiply/6/7` | Умножение двух чисел |
| `/divide/10/2` | Деление двух чисел |

Каждый блок содержит:
- Путь эндпоинта (ссылка)
- Кнопку **«Проверить»** для отправки запроса
- Поле вывода результата (JSON)

При нажатии «Проверить» кнопка блокируется на время запроса, результат отображается в поле ниже в формате JSON. Время последнего обновления показывается внизу страницы.

Все запросы к API проходят через Nginx по пути `/api/` и проксируются на Flask-бэкенд.

### Тестирование через curl

```bash
curl http://localhost:5000
curl http://localhost:5000/health
curl http://localhost:5000/info
curl http://localhost:5000/multiply/6/7
curl http://localhost:5000/divide/10/2
```

> **Примечание:** для красивого вывода в командной строке можно использовать библиотеку `colorama` (установить: `pip install colorama`).
