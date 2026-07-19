# Docker-инструкция

## Сборка образа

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

### Тестирование через curl

```bash
curl http://localhost:5000
curl http://localhost:5000/health
curl http://localhost:5000/info
curl http://localhost:5000/multiply/6/7
curl http://localhost:5000/divide/10/2
```

> **Примечание:** для красивого вывода в командной строке можно использовать библиотеку `colorama` (установить: `pip install colorama`).
