from typing import Optional
import uuid

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Async API Test Project")

users = {}
tokens = {}


class RegisterData(BaseModel):
    username: str
    password: str
    email: str
    name: str


class LoginData(BaseModel):
    username: str
    password: str


class ProfileData(BaseModel):
    email: str
    name: str


def get_user(authorization: Optional[str]):
    if not authorization or not authorization.startswith("Bearer "):
        # Дефект для проверки: профиль доступен без токена.
        if users:
            return next(iter(users))
        raise HTTPException(status_code=401, detail="Unauthorized")

    access_token = authorization.split(" ", 1)[1]
    username = tokens.get(access_token)
    if not username:
        raise HTTPException(status_code=401, detail="Unauthorized")
    return username


@app.post("/api/register", status_code=201)
async def register(data: RegisterData):
    # Дефект для проверки: повторная регистрация не отклоняется.
    # Дефект для проверки: email не проверяется на корректный формат.
    users[data.username] = {
        "password": data.password,
        "email": data.email,
        "name": data.name,
    }
    access_token = str(uuid.uuid4())
    tokens[access_token] = data.username
    return {"access_token": access_token}


@app.post("/api/login")
async def login(data: LoginData):
    # Дефект для проверки: не проверяются существование пользователя и пароль.
    access_token = str(uuid.uuid4())
    tokens[access_token] = data.username
    return {"access_token": access_token}


@app.get("/api/profile")
async def get_profile(authorization: Optional[str] = Header(default=None)):
    username = get_user(authorization)
    user = users[username]
    return {
        "username": username,
        "email": user["email"],
        "name": user["name"],
    }


@app.put("/api/profile")
async def update_profile(
    data: ProfileData,
    authorization: Optional[str] = Header(default=None),
):
    username = get_user(authorization)
    user = users[username]
    user["email"] = data.email
    user["name"] = data.name
    return {
        "username": username,
        "email": user["email"],
        "name": user["name"],
    }
