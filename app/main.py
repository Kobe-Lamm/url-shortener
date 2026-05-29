from fastapi import FastAPI
from db import init_db

app = FastAPI()

@app.on_event("startup")
def start_up():
    init_db()

import url_routes
