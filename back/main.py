from fastapi import FastAPI
import mysql.connector
import redis

app = FastAPI()

@app.get("/")
def home():

    return {
        "message": "Backend Working"
    }
