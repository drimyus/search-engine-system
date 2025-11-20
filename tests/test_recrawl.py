from app.services.crawl_service import crawl_service

def test_enqueue_recrawl():
    job_id = crawl_service.enqueue_recrawl("http://example.com")
    assert job_id in crawl_service.RECrawl_JOBS
