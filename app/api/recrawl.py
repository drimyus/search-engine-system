from fastapi import APIRouter, HTTPException
from app.schemas.crawl import RecrawlRequest, RecrawlStatus
from app.services.crawl_service import CrawlService

router = APIRouter()

@router.post("/", response_model=RecrawlStatus)
async def request_recrawl(body: RecrawlRequest):
    job_id = CrawlService().enqueue_recrawl(body.url)
    return RecrawlStatus(job_id=job_id, status="queued")

@router.get("/{job_id}", response_model=RecrawlStatus)
async def get_status(job_id: str):
    status = CrawlService().get_status(job_id)
    if status == "not_found":
        raise HTTPException(status_code=404, detail="Job not found")
    return RecrawlStatus(job_id=job_id, status=status)
