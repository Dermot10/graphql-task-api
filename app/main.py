
from fastapi import FastAPI, Depends
import strawberry
from strawberry.fastapi import GraphQLRouter
from .database import engine, Base, get_db
from .schema import schema
from . import models
from .init_db import create_table

app = FastAPI(title="Task Management System")


def get_context(db=Depends(get_db)):
    return {"db": db}


graphql_app = strawberry.fastapi.GraphQLRouter(
    schema, context_getter=get_context)
app.include_router(graphql_app, prefix="/graphql")


@app.on_event("startup")
def on_startup():
    print("Creating tables...")
    create_table()
    print("Table creation complete")


@app.get("/")
def health_endpoint():
    return {"msg": "Server is alive and working!"}
