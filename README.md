![project workflow](https://github.com/MatveyLinkov/Django-project/actions/workflows/django.yml/badge.svg)
# Инструкция по запуску проекта
## Создать виртуальное окружение
```bash
python -m venv venv
```
## Активировать виртуальное окружение
### Linux/macOS
```bash
source venv/bin/activate
```
### Windows
```bash
venv\Scripts\activate.bat
```
## Установить зависимости
```bash
pip install -r requirements.txt
```
## Перейти в lyceum/lyceum и создать файл .env с содержимым:
```bash
SECRET_KEY=h^z13$qr_s_wd65@gnj7a=xs7t05$w7q8!x_8zsld#
DEBUG=True
ALLOWED_HOSTS=127.0.0.1
```
## Запустить проект
```bash
python lyceum/manage.py runserver
```
