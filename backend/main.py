from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uuid
from datetime import datetime

app = FastAPI(title="GameHub API", version="1.0")

# CORS для фронтенда
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Модели данных
class User(BaseModel):
    id: str
    username: str
    email: str
    avatar: Optional[str] = None
    created_at: str
    settings: dict = {}

class Game(BaseModel):
    id: str
    title: str
    description: str
    author_id: str
    code: str
    thumbnail: Optional[str] = None
    plays: int = 0
    created_at: str

class UserCreate(BaseModel):
    username: str
    email: str

class GameCreate(BaseModel):
    title: str
    description: str
    author_id: str
    code: str

# Хранилище в памяти (для демо)
users_db = {}
games_db = {}

@app.get("/")
def read_root():
    return {"message": "Welcome to GameHub API"}

# Пользователи
@app.post("/users/", response_model=User)
def create_user(user: UserCreate):
    user_id = str(uuid.uuid4())
    new_user = User(
        id=user_id,
        username=user.username,
        email=user.email,
        created_at=datetime.now().isoformat(),
        settings={"theme": "dark", "notifications": True}
    )
    users_db[user_id] = new_user
    return new_user

@app.get("/users/{user_id}", response_model=User)
def get_user(user_id: str):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    return users_db[user_id]

@app.put("/users/{user_id}/settings")
def update_user_settings(user_id: str, settings: dict):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    users_db[user_id].settings.update(settings)
    return users_db[user_id]

# Игры
@app.post("/games/", response_model=Game)
def create_game(game: GameCreate):
    game_id = str(uuid.uuid4())
    new_game = Game(
        id=game_id,
        title=game.title,
        description=game.description,
        author_id=game.author_id,
        code=game.code,
        created_at=datetime.now().isoformat()
    )
    games_db[game_id] = new_game
    return new_game

@app.get("/games/", response_model=List[Game])
def get_games():
    return list(games_db.values())

@app.get("/games/{game_id}", response_model=Game)
def get_game(game_id: str):
    if game_id not in games_db:
        raise HTTPException(status_code=404, detail="Game not found")
    games_db[game_id].plays += 1
    return games_db[game_id]

@app.delete("/games/{game_id}")
def delete_game(game_id: str):
    if game_id not in games_db:
        raise HTTPException(status_code=404, detail="Game not found")
    del games_db[game_id]
    return {"message": "Game deleted"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
