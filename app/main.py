from fastapi import FastAPI
from app.api.search import router as search_router
from app.api.recrawl import router as recrawl_router

app = FastAPI(title="Scalable Search Engine")

app.include_router(search_router, prefix="/search", tags=["Search"])
app.include_router(recrawl_router, prefix="/recrawl", tags=["Recrawl"])