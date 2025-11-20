from pydantic import BaseModel
from typing import List

class SearchRequest(BaseModel):
    q: str
    limit: int = 10

class SearchResult(BaseModel):
    url: str
    score: float

class SearchResponse(BaseModel):
    query: str
    results: List[SearchResult]
