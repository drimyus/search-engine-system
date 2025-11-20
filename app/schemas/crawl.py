from pydantic import BaseModel

class RecrawlRequest(BaseModel):
    url: str

class RecrawlStatus(BaseModel):
    job_id: str
    status: str  # queued, processing, done
