import uuid
from typing import Dict

"""
simple recrawl workflow.

jobs are stored in-memory. In real life:
- jobs would go into SQS
- crawler workers on ECS would pick them up
- indexer would update the inverted index
"""

RECrawl_JOBS: Dict[str, str] = {}

class CrawlService:
    def enqueue_recrawl(self, url: str) -> str:
        job_id = str(uuid.uuid4())
        RECrawl_JOBS[job_id] = "queued"
        return job_id

    def get_status(self, job_id: str) -> str:
        return RECrawl_JOBS.get(job_id, "not_found")

crawl_service = CrawlService()
