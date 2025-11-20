# Scalable Search Engine

This repository contains a small, representative implementation of a scalable search engine API.  
It’s not meant to be production-ready; instead, it highlights how I typically structure services, think about system boundaries, and design interfaces that can grow with load.

I kept the solution intentionally compact to focus on the core ideas rather than a full crawler/indexer implementation.

AI Assistance:
I used an AI assistant to help refine the wording and formatting of this README. 
All architecture, APIs, and implementation decisions were done manually based on my engineering experience.


The exercise covers three main workflows:

1. **Crawling / Recrawling** (request-driven, queued)
2. **Indexing** (tokenization + inverted index updates)
3. **Searching** (low-latency keyword queries)

---

## Architecture Overview

The system is split into three logical surfaces:

### **1. Crawler Workers**
These would run on something like ECS/Fargate in a real deployment.  
Workers read from an SQS queue, fetch the page, extract text, and push parsed documents to the indexing layer.

### **2. Indexer Service**
Responsible for tokenizing content and updating the inverted index.  
Decoupling this from crawling prevents CPU-heavy workloads from affecting latency-sensitive paths.

### **3. Search API (FastAPI)**
A lightweight read-optimized surface that retrieves tokens, performs a simple ranking pass, and returns results.


The overall flow looks like this:

```mermaid
flowchart LR

    subgraph Crawler["Crawler Workers (ECS/Fargate)"]
        F[Fetcher] --> T[Text Extractor]
        T --> Q1[SQS: Parsed Pages]
    end

    subgraph Indexer["Indexer Service"]
        Q1 --> IDX[Index Builder]
        IDX --> INV[(Inverted Index Store: DynamoDB/ElasticSearch)]
        IDX --> META[(Metadata Store: S3)]
    end

    subgraph API["Search API (FastAPI)"]
        U((User)) --> SVC[Search Service]
        SVC --> INV
    end

    subgraph Recrawl["Recrawl API"]
        U2((Client)) --> RC[Recrawl Request]
        RC --> Q2[SQS: Recrawl Jobs]
        Q2 --> Crawler
    end


