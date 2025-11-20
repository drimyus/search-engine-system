from typing import List, Dict

MOCK_INDEX = {
    "fastapi": [{"url": "https://fastapi.tiangolo.com", "score": 0.96}],
    "search": [
        {"url": "https://example.com/search", "score": 0.88},
        {"url": "https://another.com/query", "score": 0.74},
    ],
}

class SearchService:
    def search(self, query: str, limit: int = 10) -> List[Dict]:
        tokens = query.lower().split()

        results = []
        for token in tokens:
            if token in MOCK_INDEX:
                results.extend(MOCK_INDEX[token])

        results.sort(key=lambda x: x["score"], reverse=True)

        return results[:limit]

search_service = SearchService()
