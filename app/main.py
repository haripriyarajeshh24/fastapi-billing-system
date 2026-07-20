from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.routers import product
from app.routers import home
from app.routers import billing
from app.database import Base, engine
import app.models


# Create all tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Billing System",
    version="1.0.0"
)

app.include_router(product.router)
app.include_router(home.router)
app.include_router(billing.router)


templates = Jinja2Templates(
    directory="app/templates"
)

app.mount(
    "/static",
    StaticFiles(directory="app/static"),
    name="static"
)


@app.get("/")
def home():
    return {"message": "Billing System Running"}


@app.get("/health")
def health():
    return {
        "status": "Healthy"
    }