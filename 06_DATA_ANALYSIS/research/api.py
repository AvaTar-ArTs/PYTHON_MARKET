"""
Epstein Archive API
FastAPI backend with search, RAG, and graph endpoints
"""

import os
import tempfile
from typing import Optional
from datetime import datetime

from fastapi import FastAPI, UploadFile, File, Query, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

# Local imports
from processing.ingest import DocumentIngester
from processing.entity_extractor import EntityExtractor
from search import DocumentIndexer
from graph import GraphBuilder
from rag import RAGEngine

# Initialize FastAPI
app = FastAPI(
    title="Epstein Archive API",
    description="AI-powered document intelligence for the Epstein files",
    version="1.0.0",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services (lazy loading)
_services = {}


def get_ingester():
    if "ingester" not in _services:
        _services["ingester"] = DocumentIngester(
            storage_path=os.environ.get("DOCUMENT_STORAGE_PATH", "/data/documents")
        )
    return _services["ingester"]


def get_indexer():
    if "indexer" not in _services:
        _services["indexer"] = DocumentIndexer()
    return _services["indexer"]


def get_extractor():
    if "extractor" not in _services:
        _services["extractor"] = EntityExtractor()
    return _services["extractor"]


def get_graph():
    if "graph" not in _services:
        _services["graph"] = GraphBuilder()
    return _services["graph"]


def get_rag():
    if "rag" not in _services:
        _services["rag"] = RAGEngine(indexer=get_indexer())
    return _services["rag"]


# Pydantic models
class QuestionRequest(BaseModel):
    question: str
    max_sources: int = 10


class VerifyRequest(BaseModel):
    claim: str


class EntitySummaryRequest(BaseModel):
    entity_name: str


# Health check
@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "1.0.0",
    }


# Document endpoints
@app.post("/api/upload")
async def upload_document(
    file: UploadFile = File(...),
    source: str = Query("upload", description="Document source"),
):
    """Upload and process a document"""
    with tempfile.NamedTemporaryFile(delete=False, suffix=file.filename) as tmp:
        content = await file.read()
        tmp.write(content)
        tmp_path = tmp.name

    try:
        ingester = get_ingester()
        doc = ingester.ingest_file(tmp_path, source)

        extractor = get_extractor()
        entities = extractor.extract(doc.get("content", ""))
        doc["entities"] = entities

        indexer = get_indexer()
        indexer.index_document(doc)

        graph = get_graph()
        graph.add_document(doc)

        return {
            "status": "success",
            "document_id": doc["id"],
            "filename": file.filename,
            "entities_extracted": extractor.get_entity_summary(entities),
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        os.unlink(tmp_path)


@app.get("/api/document/{doc_id}")
async def get_document(doc_id: str):
    indexer = get_indexer()
    doc = indexer.get_document(doc_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    return doc


# Search endpoints
@app.get("/api/search")
async def search_documents(
    q: str = Query(..., description="Search query"),
    source: Optional[str] = Query(None, description="Filter by source"),
    date_from: Optional[str] = Query(None, description="Start date (YYYY-MM-DD)"),
    date_to: Optional[str] = Query(None, description="End date (YYYY-MM-DD)"),
    entity: Optional[str] = Query(None, description="Filter by entity name"),
    limit: int = Query(20, le=100, description="Max results"),
):
    indexer = get_indexer()
    results = indexer.search(
        query=q,
        limit=limit,
        source=source,
        date_from=date_from,
        date_to=date_to,
        entity=entity,
    )
    return {"query": q, "results": results, "count": len(results)}


@app.get("/api/search/hybrid")
async def hybrid_search(
    q: str = Query(..., description="Search query"),
    limit: int = Query(20, le=100),
    alpha: float = Query(0.5, ge=0, le=1),
):
    indexer = get_indexer()
    results = indexer.hybrid_search(query=q, limit=limit, alpha=alpha)
    return {
        "query": q,
        "results": results,
        "count": len(results),
        "search_type": "hybrid",
        "alpha": alpha,
    }


# RAG endpoints
@app.post("/api/ask")
async def ask_question(request: QuestionRequest):
    rag = get_rag()
    return rag.query(question=request.question, max_context_chunks=request.max_sources)


@app.post("/api/verify")
async def verify_claim(request: VerifyRequest):
    rag = get_rag()
    return rag.verify_claim(claim=request.claim)


@app.post("/api/entity/summary")
async def entity_summary(request: EntitySummaryRequest):
    rag = get_rag()
    return rag.summarize_entity(entity_name=request.entity_name)


# Graph endpoints
@app.get("/api/entity/{entity_name}")
async def get_entity(entity_name: str):
    graph = get_graph()
    entity = graph.get_entity(entity_name)
    if not entity:
        raise HTTPException(status_code=404, detail="Entity not found")

    indexer = get_indexer()
    docs = indexer.search(entity_name, limit=20, entity=entity_name.lower())
    return {"entity": entity, "documents": docs, "document_count": len(docs)}


@app.get("/api/entity/{entity_name}/network")
async def get_entity_network(entity_name: str, depth: int = Query(2, ge=1, le=4)):
    graph = get_graph()
    return graph.get_entity_network(entity_name, depth=depth)


@app.get("/api/path")
async def find_path(
    from_entity: str = Query(..., description="Starting entity"),
    to_entity: str = Query(..., description="Target entity"),
    max_depth: int = Query(6, ge=1, le=10),
):
    graph = get_graph()
    paths = graph.find_path(from_entity, to_entity, max_depth=max_depth)
    return {
        "from": from_entity,
        "to": to_entity,
        "paths": paths,
        "path_count": len(paths),
    }


@app.get("/api/graph/top-connected")
async def top_connected(limit: int = Query(20, le=100)):
    graph = get_graph()
    return {"entities": graph.get_most_connected(limit=limit)}


@app.get("/api/stats")
async def get_stats():
    indexer = get_indexer()
    return {
        "documents": indexer.get_stats(),
        "sources": ["DOJ", "House Oversight", "Bloomberg", "Court Filings", "FOIA"],
        "last_updated": datetime.utcnow().isoformat(),
    }


# Serve frontend
frontend_path = os.path.join(os.path.dirname(__file__), "..", "frontend", "static")
if os.path.exists(frontend_path):
    app.mount("/static", StaticFiles(directory=frontend_path), name="static")

    @app.get("/", response_class=HTMLResponse)
    async def root():
        index_path = os.path.join(frontend_path, "index.html")
        if os.path.exists(index_path):
            with open(index_path) as f:
                return HTMLResponse(content=f.read())
        return HTMLResponse(content="<h1>Epstein Archive API</h1>")

else:

    @app.get("/")
    async def root():
        return {"message": "Epstein Archive API", "docs": "/docs"}
