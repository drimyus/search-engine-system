from app.services.search_service import search_service

def test_basic_search():
    results = search_service.search("fastapi")
    assert len(results) == 1
    assert results[0]["url"] == "https://fastapi.tiangolo.com"
