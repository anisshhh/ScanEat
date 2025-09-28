from fastapi import FastAPI
from api.routes import router

app = FastAPI(title="ScanEat API")

# include API routes
app.include_router(router)
