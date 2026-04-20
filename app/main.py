from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from api.routes import router

app =  FastAPI(title = 'Rag system', description = 'python tuttorial for rag system')

app.add_middleware(
    CORSMiddleware,
    allow_origins = ['*'],
    allowed_header = '*',
    allowed_methods = ['*'],
)

app.include_router(router)

