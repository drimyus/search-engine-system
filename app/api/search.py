from fastapi import APIRouter
from app.schemas.search import SearchResponse, SearchResult
from app.services.search_service import search_service

router = APIRouter()

@router.get("/", response_model=SearchResponse)
async def search(q: str, limit: int = 10):
    results = search_service.search(q, limit)
    return SearchResponse(
        query=q,
        results=[SearchResult(**r) for r in results],
    )
