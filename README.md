# 🎮 GameHub - Платформа для игр

Стильный минималистичный сайт с простыми играми, анимациями, профилями пользователей и возможностью создания своих игр.

## 🚀 Возможности

- **Красивый дизайн** - градиенты, анимации, современный UI
- **Профиль пользователя** - статистика, настройки, аватар
- **Создание игр** - публикуйте свои HTML/JS игры
- **API backend** - FastAPI REST API
- **Анимации** - плавные переходы и эффекты

## 📁 Структура проекта

```
/workspace
├── backend/
│   ├── main.py              # FastAPI сервер
│   └── requirements.txt     # Зависимости Python
└── frontend/
    └── index.html          # Frontend приложение
```

## 🔧 Запуск

### 1. Backend (API)

```bash
cd /workspace/backend
pip install -r requirements.txt
python main.py
```

API будет доступен на: http://localhost:8000

Swagger документация: http://localhost:8000/docs

### 2. Frontend

Просто откройте файл `/workspace/frontend/index.html` в браузере или используйте любой HTTP сервер:

```bash
cd /workspace/frontend
python -m http.server 3000
```

Frontend будет доступен на: http://localhost:3000

## 🎯 API Endpoints

### Пользователи
- `POST /users/` - Создать пользователя
- `GET /users/{user_id}` - Получить пользователя
- `PUT /users/{user_id}/settings` - Обновить настройки

### Игры
- `POST /games/` - Создать игру
- `GET /games/` - Получить все игры
- `GET /games/{game_id}` - Получить игру (увеличивает счётчик запусков)
- `DELETE /games/{game_id}` - Удалить игру

## 💡 Пример использования

1. Откройте frontend в браузере
2. Автоматически создаётся демо-пользователь
3. Перейдите в "Создать игру"
4. Введите название, описание и код игры (HTML/JS)
5. Опубликуйте игру
6. Игра появится в списке, а статистика обновится в профиле

## 🎨 Технологии

- **Backend**: FastAPI, Uvicorn, Pydantic
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Стили**: CSS Variables, Flexbox, Grid, Animations
- **Дизайн**: Минимализм, градиенты, glassmorphism

## 🌟 Особенности дизайна

- Анимированный логотип
- Пульсирующие кнопки
- Плавное появление контента
- Hover-эффекты на карточках
- Уведомления о действиях
- Адаптивная вёрстка
