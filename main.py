from fastapi import FastAPI
from fastapi.exceptions import HTTPException

from database import Base,engine
from routers.students import router
from exception_handler import http_exception_handler

Base.metadata.create_all(bind=engine)

app=FastAPI()

app.include_router(router)

app.add_exception_handler(
    HTTPException,
    http_exception_handler
)