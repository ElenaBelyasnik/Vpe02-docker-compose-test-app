# Docker-инструкция

## Docker Compose (рекомендуется)

Готовые образы загружаются с Docker Hub:

### Шаг 1: Запустите приложение

```bash
# Запуск (образы скачаются автоматически)
docker-compose up

# Запуск в фоновом режиме
docker-compose up -d
```

Docker автоматически скачает образы `elenabel/python-test-app:latest` и `elenabel/python-test-frontend:latest` с Docker Hub.

### Шаг 2: Проверьте, что контейнеры работают

```bash
# Список запущенных контейнеров
docker-compose ps

# Логи
docker-compose logs -f
```

### Шаг 3: Остановка

```bash
# Остановка
docker-compose down
```

Фронтенд доступен по адресу: [http://localhost:80](http://localhost:80)
Бэкенд API доступен по адресу: [http://localhost:5000](http://localhost:5000)

## Запуск на другом компьютере

### Шаг 1: Установите Docker Desktop

Скачайте и установите Docker Desktop:
- https://www.docker.com/products/docker-desktop/

### Шаг 2: Создайте файл docker-compose.yml

Создайте файл `docker-compose.yml` в пустой папке со следующим содержимым:

```yaml
services:
  flask:
    image: elenabel/python-test-app:latest
    container_name: flask-app
    ports:
      - "5000:5000"
    environment:
      - FLASK_ENV=production
    restart: unless-stopped

  frontend:
    image: elenabel/python-test-frontend:latest
    container_name: frontend-app
    ports:
      - "80:80"
    depends_on:
      - flask
    restart: unless-stopped
```

### Шаг 3: Запустите приложение

```bash
# Запуск (образы скачаются с Docker Hub автоматически)
docker-compose up -d

# Проверка
docker-compose ps

# Логи
docker-compose logs -f
```

### Шаг 4: Откройте в браузере

- Фронтенд: [http://localhost](http://localhost)
- Бэкенд API: [http://localhost:5000](http://localhost:5000)

### Шаг 5: Остановка

```bash
docker-compose down
```

**Всё! Ничего больше настраивать не нужно.**

| Образ | Реестр |
|---|---|
| `elenabel/python-test-app:latest` | [Docker Hub](https://hub.docker.com/r/elenabel/python-test-app) |
| `elenabel/python-test-frontend:latest` | [Docker Hub](https://hub.docker.com/r/elenabel/python-test-frontend) |

```bash
```bash
# Поиск образов
docker search elenabel

# Проверка доступных образов
docker images elenabel
```

## Пуш образов в Docker Hub

### Шаг 1: Проверьте, что образы собраны локально

```bash
docker images
```

Вы должны увидеть `vpe02-flask:latest` и `vpe02-frontend:latest`.

### Шаг 2: Пометьте образы тегом Docker Hub

```bash
# Бэкенд
docker tag vpe02-flask:latest elenabel/python-test-app:latest

# Фронтенд
docker tag vpe02-frontend:latest elenabel/python-test-frontend:latest
```

### Шаг 3: Войдите в Docker Hub

```bash
docker login
```

Введите логин `elenabel` и пароль от Docker Hub.

### Шаг 4: Запушьте образы

```bash
# Бэкенд
docker push elenabel/python-test-app:latest

# Фронтенд
docker push elenabel/python-test-frontend:latest
```

### Шаг 5: Проверьте результат

Откройте в браузере:
- https://hub.docker.com/r/elenabel/python-test-app
- https://hub.docker.com/r/elenabel/python-test-frontend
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
