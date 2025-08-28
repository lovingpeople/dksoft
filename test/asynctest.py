#!/usr/bin/env python

from fastapi import FastAPI
import time
import uvicorn


app = FastAPI()

user = ""

def get_user():
    return user


def open_api(data):
    time.sleep(10)
    user = data
    return {"name": user}


@app.post("/change_user/")
async def create_item(user_name: str):
    value = open_api(user_name)
    print(value.name)
    return {"user_name": value.name}

@app.get("/")
async def read_root():
    user = await get_user()
    print(user)
    return {"message": "Hello, FastAPI"}

if __name__ == "__main__":
    uvicorn.run("asynctest:app", host="0.0.0.0", port=8432)

