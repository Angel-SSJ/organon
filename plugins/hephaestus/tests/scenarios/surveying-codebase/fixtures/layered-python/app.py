import sqlite3

import uvicorn
from fastapi import FastAPI

from api.routes import router

app = FastAPI(title="ledgerline")
app.include_router(router)


def open_db(path: str = "ledgerline.db") -> sqlite3.Connection:
    return sqlite3.connect(path)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
