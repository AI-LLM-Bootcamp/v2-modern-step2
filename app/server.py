from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from typing import AsyncGenerator
import asyncio
import json

from app.rag_chain import final_chain

app = FastAPI(
    title="Modern RAG API",
    description="A modern RAG application for querying PDF documents (2025 update)",
    version="2.0.0"
)


class QueryRequest(BaseModel):
    question: str


class QueryResponse(BaseModel):
    answer: str
    docs: list = []


@app.get("/")
async def redirect_root_to_docs():
    return RedirectResponse("/docs")


@app.post("/query", response_model=QueryResponse)
async def query_documents(request: QueryRequest):
    """
    Query the RAG system with a question about the uploaded documents.
    """
    try:
        # Use the enhanced RAG chain that returns both answer and docs
        result = await final_chain.ainvoke({"question": request.question})
        return QueryResponse(
            answer=str(result.get("answer", "")),
            docs=[doc.page_content for doc in result.get("docs", [])]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")


@app.post("/stream")
async def stream_query(request: QueryRequest):
    """
    Stream the RAG response for real-time interaction.
    """
    async def generate_response():
        try:
            async for chunk in final_chain.astream({"question": request.question}):
                yield f"data: {json.dumps({'chunk': str(chunk)})}\n\n"
        except Exception as e:
            yield f"data: {json.dumps({'error': str(e)})}\n\n"
    
    from fastapi.responses import StreamingResponse
    return StreamingResponse(
        generate_response(),
        media_type="text/plain",
        headers={"Cache-Control": "no-cache", "Connection": "keep-alive"}
    )


@app.get("/health")
async def health_check():
    """
    Simple health check endpoint.
    """
    return {"status": "healthy", "version": "2.0.0"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)